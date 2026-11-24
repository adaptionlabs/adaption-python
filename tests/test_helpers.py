from __future__ import annotations

import os
import asyncio
import pathlib
import tempfile
from typing import Any, Literal
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest

from adaption._types import omit
from adaption.lib.upload import (
    S3_PUT_TIMEOUT,
    S3_PUT_CHUNK_SIZE,
    put_to_s3,
    do_upload_file,
    async_put_to_s3,
    async_do_upload_file,
)
from adaption.lib.polling import (
    TRAINING_TERMINAL_STATUSES,
    DatasetTimeout,
    TrainingTimeout,
    poll_until_terminal,
    async_poll_until_terminal,
)
from adaption.types.dataset import Dataset
from adaption.lib.datasets_helpers import (
    DatasetsHelpersMixin,
    AsyncDatasetsHelpersMixin,
    _sample_rate_for,  # pyright: ignore[reportPrivateUsage]
)
from adaption.types.autoscientist_run import AutoscientistRun
from adaption.types.dataset_create_response import UploadInstructions, DatasetCreateResponse
from adaption.types.dataset_localize_params import Pair
from adaption.types.dataset_get_status_response import DatasetGetStatusResponse
from adaption.types.dataset_get_evaluation_response import DatasetGetEvaluationResponse
from adaption.types.datasets.upload_complete_by_id_response import UploadCompleteByIDResponse

Status = Literal["pending", "running", "awaiting_input", "succeeded", "failed"]
JobStatus = Literal["pending", "running", "succeeded", "failed", "cancelled"]
EvaluationStatus = Literal["pending", "running", "succeeded", "failed", "skipped"]


def _status(status: Status) -> DatasetGetStatusResponse:
    return DatasetGetStatusResponse(dataset_id="ds-1", status=status)


def _job(status: JobStatus) -> AutoscientistRun:
    return AutoscientistRun(
        id="job-1",
        created_at=datetime(2026, 1, 1),
        dataset_id="ds-1",
        download_available=status == "succeeded",
        iterations_completed=0,
        max_iterations=3,
        status=status,
        target_win_rate=0.8,
        training_method="instruction",
    )


class TestPollUntilTerminal:
    def test_returns_immediately_on_succeeded(self) -> None:
        get_status = MagicMock(return_value=_status("succeeded"))
        result = poll_until_terminal(get_status, "ds-1")
        assert result.status == "succeeded"
        get_status.assert_called_once_with("ds-1")

    def test_returns_immediately_on_failed(self) -> None:
        get_status = MagicMock(return_value=_status("failed"))
        result = poll_until_terminal(get_status, "ds-1")
        assert result.status == "failed"

    def test_polls_until_succeeded(self) -> None:
        get_status = MagicMock(side_effect=[_status("pending"), _status("running"), _status("succeeded")])
        with patch("adaption.lib.polling.time.sleep"):
            result = poll_until_terminal(get_status, "ds-1", initial_interval=1.0)
        assert result.status == "succeeded"
        assert get_status.call_count == 3

    def test_exponential_backoff(self) -> None:
        get_status = MagicMock(
            side_effect=[
                _status("pending"),
                _status("pending"),
                _status("pending"),
                _status("succeeded"),
            ]
        )
        with patch("adaption.lib.polling.time.sleep") as mock_sleep:
            poll_until_terminal(get_status, "ds-1", initial_interval=1.0, max_interval=10.0)
        sleeps = [c.args[0] for c in mock_sleep.call_args_list]
        assert sleeps == [1.0, 2.0, 4.0]

    def test_max_interval_cap(self) -> None:
        get_status = MagicMock(side_effect=[_status("pending")] * 5 + [_status("succeeded")])
        with patch("adaption.lib.polling.time.sleep") as mock_sleep:
            poll_until_terminal(get_status, "ds-1", initial_interval=1.0, max_interval=3.0)
        sleeps = [c.args[0] for c in mock_sleep.call_args_list]
        assert all(s <= 3.0 for s in sleeps)

    def test_timeout_raises(self) -> None:
        get_status = MagicMock(return_value=_status("pending"))
        with patch("adaption.lib.polling.time.sleep"):
            with patch("adaption.lib.polling.time.monotonic", side_effect=[0.0, 0.5, 1.5]):
                with pytest.raises(DatasetTimeout, match="did not complete within"):
                    poll_until_terminal(get_status, "ds-1", timeout=1.0, initial_interval=0.5)


class TestTrainingPolling:
    """Training statuses add `cancelled` as terminal, which datasets never return."""

    def test_cancelled_is_terminal_for_training(self) -> None:
        get_status = MagicMock(return_value=_job("cancelled"))
        result = poll_until_terminal(
            get_status,
            "job-1",
            terminal_statuses=TRAINING_TERMINAL_STATUSES,
            timeout_error=TrainingTimeout,
        )
        assert result.status == "cancelled"
        get_status.assert_called_once_with("job-1")

    def test_cancelled_is_not_terminal_for_datasets(self) -> None:
        """Guards the default: the dataset path must not stop on a training-only status."""
        get_status = MagicMock(side_effect=[_job("cancelled"), _job("succeeded")])
        with patch("adaption.lib.polling.time.sleep"):
            result = poll_until_terminal(get_status, "ds-1", initial_interval=1.0)
        assert result.status == "succeeded"
        assert get_status.call_count == 2

    def test_polls_until_succeeded(self) -> None:
        get_status = MagicMock(side_effect=[_job("pending"), _job("running"), _job("succeeded")])
        with patch("adaption.lib.polling.time.sleep"):
            result = poll_until_terminal(
                get_status,
                "job-1",
                initial_interval=1.0,
                terminal_statuses=TRAINING_TERMINAL_STATUSES,
                timeout_error=TrainingTimeout,
            )
        assert result.status == "succeeded"
        assert get_status.call_count == 3

    def test_timeout_raises_training_timeout(self) -> None:
        get_status = MagicMock(return_value=_job("running"))
        with patch("adaption.lib.polling.time.sleep"):
            with patch("adaption.lib.polling.time.monotonic", side_effect=[0.0, 0.5, 1.5]):
                with pytest.raises(TrainingTimeout, match="Training run job-1 did not complete"):
                    poll_until_terminal(
                        get_status,
                        "job-1",
                        timeout=1.0,
                        initial_interval=0.5,
                        terminal_statuses=TRAINING_TERMINAL_STATUSES,
                        timeout_error=TrainingTimeout,
                    )

    def test_timeout_carries_last_status(self) -> None:
        get_status = MagicMock(return_value=_job("running"))
        with patch("adaption.lib.polling.time.sleep"):
            with patch("adaption.lib.polling.time.monotonic", side_effect=[0.0, 0.5, 1.5]):
                with pytest.raises(TrainingTimeout) as excinfo:
                    poll_until_terminal(
                        get_status,
                        "job-1",
                        timeout=1.0,
                        initial_interval=0.5,
                        terminal_statuses=TRAINING_TERMINAL_STATUSES,
                        timeout_error=TrainingTimeout,
                    )
        assert excinfo.value.resource_id == "job-1"
        assert excinfo.value.last_status == "running"

    async def test_async_polls_until_succeeded(self) -> None:
        get_status = AsyncMock(side_effect=[_job("running"), _job("succeeded")])
        with patch("asyncio.sleep", new=AsyncMock()):
            result = await async_poll_until_terminal(
                get_status,
                "job-1",
                initial_interval=1.0,
                terminal_statuses=TRAINING_TERMINAL_STATUSES,
                timeout_error=TrainingTimeout,
            )
        assert result.status == "succeeded"
        assert get_status.call_count == 2


class TestDoUploadFile:
    def test_raises_on_missing_file(self) -> None:
        with pytest.raises(FileNotFoundError, match="does not exist"):
            do_upload_file(MagicMock(), MagicMock(), "/nonexistent/data.csv")

    def test_raises_on_directory(self, tmp_path: pathlib.Path) -> None:
        with pytest.raises(ValueError, match="not a file"):
            do_upload_file(MagicMock(), MagicMock(), str(tmp_path))

    def test_raises_on_unsupported_extension(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".xml", delete=False) as f:
            f.write(b"data")
            f.flush()
            try:
                with pytest.raises(ValueError, match="Unsupported file format"):
                    do_upload_file(MagicMock(), MagicMock(), f.name)
            finally:
                os.unlink(f.name)

    def test_full_flow(self) -> None:
        create_resp = DatasetCreateResponse(
            dataset_id="ds-123",
            status="pending",
            upload_instructions=UploadInstructions(
                method="PUT",
                s3_key="datasets/ds-123.csv",
                url="https://s3.example.com/presigned",
            ),
        )
        complete_resp = UploadCompleteByIDResponse(dataset_id="ds-123", status="processing")

        datasets = MagicMock()
        datasets.create = MagicMock(return_value=create_resp)
        upload = MagicMock()
        upload.complete_by_id = MagicMock(return_value=complete_resp)

        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            f.write(b"col1,col2\na,b\n")
            f.flush()
            try:
                with patch("adaption.lib.upload.httpx") as mock_httpx:
                    mock_resp = MagicMock()
                    mock_resp.raise_for_status = MagicMock()
                    mock_httpx.put = MagicMock(return_value=mock_resp)

                    result = do_upload_file(datasets, upload, f.name)

                    datasets.create.assert_called_once()
                    assert "type" not in datasets.create.call_args[1]["source"]
                    assert datasets.create.call_args[1]["source"]["file_format"] == "csv"
                    mock_httpx.put.assert_called_once()
                    upload.complete_by_id.assert_called_once()
                    assert result.dataset_id == "ds-123"
            finally:
                os.unlink(f.name)

    def test_custom_name(self) -> None:
        create_resp = DatasetCreateResponse(
            dataset_id="ds-456",
            status="pending",
            upload_instructions=UploadInstructions(method="PUT", s3_key="k", url="https://s3.example.com/x"),
        )
        complete_resp = UploadCompleteByIDResponse(dataset_id="ds-456", status="processing")

        datasets = MagicMock()
        datasets.create = MagicMock(return_value=create_resp)
        upload = MagicMock()
        upload.complete_by_id = MagicMock(return_value=complete_resp)

        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
            f.write(b"[]")
            f.flush()
            try:
                with patch("adaption.lib.upload.httpx") as mock_httpx:
                    mock_httpx.put = MagicMock(return_value=MagicMock())
                    do_upload_file(datasets, upload, f.name, name="custom-name")
                    assert datasets.create.call_args[1]["source"]["name"] == "custom-name"
            finally:
                os.unlink(f.name)

    @pytest.mark.parametrize(
        ("suffix", "file_format"),
        [
            (".pdf", "pdf"),
            (".docx", "docx"),
            (".pptx", "pptx"),
            (".xlsx", "xlsx"),
            (".html", "html"),
            (".zip", "zip"),
            (".txt", "txt"),
            (".PDF", "pdf"),
        ],
    )
    def test_uploads_non_tabular_formats(self, tmp_path: pathlib.Path, suffix: str, file_format: str) -> None:
        create_resp = DatasetCreateResponse(
            dataset_id="ds-789",
            status="pending",
            upload_instructions=UploadInstructions(method="PUT", s3_key="k", url="https://s3.example.com/x"),
        )
        complete_resp = UploadCompleteByIDResponse(dataset_id="ds-789", status="awaiting_preprocessing")

        datasets = MagicMock()
        datasets.create = MagicMock(return_value=create_resp)
        upload = MagicMock()
        upload.complete_by_id = MagicMock(return_value=complete_resp)

        path = tmp_path / f"report{suffix}"
        path.write_bytes(b"data")

        with patch("adaption.lib.upload.httpx") as mock_httpx:
            mock_httpx.put = MagicMock(return_value=MagicMock())
            result = do_upload_file(datasets, upload, path)

        assert datasets.create.call_args[1]["source"] == {"file_format": file_format, "name": "report"}
        mock_httpx.put.assert_called_once()
        upload.complete_by_id.assert_called_once()
        assert result.dataset_id == "ds-789"

    def test_raw_rejects_non_tabular_before_create(self, tmp_path: pathlib.Path) -> None:
        path = tmp_path / "report.pdf"
        path.write_bytes(b"data")
        datasets = MagicMock()

        with pytest.raises(ValueError, match="needs a tabular file"):
            do_upload_file(
                datasets,
                MagicMock(),
                path,
                processing_mode="raw",
                column_mapping={"prompt": "q", "completion": "a"},
            )
        datasets.create.assert_not_called()

    def test_deletes_the_dataset_when_the_put_fails(self, tmp_path: pathlib.Path) -> None:
        path = tmp_path / "qa.csv"
        path.write_bytes(b"q,a\n")
        datasets = MagicMock()
        datasets.create = MagicMock(
            return_value=DatasetCreateResponse(
                dataset_id="ds-orphan",
                status="pending",
                upload_instructions=UploadInstructions(method="PUT", s3_key="k", url=_S3_URL),
            )
        )
        upload = MagicMock()

        with patch("adaption.lib.upload.put_to_s3", side_effect=httpx.ConnectTimeout("handshake")):
            with pytest.raises(httpx.ConnectTimeout):
                do_upload_file(datasets, upload, path)

        datasets.delete.assert_called_once_with("ds-orphan")
        upload.complete_by_id.assert_not_called()

    def test_deletes_the_dataset_when_the_put_is_interrupted(self, tmp_path: pathlib.Path) -> None:
        path = tmp_path / "qa.csv"
        path.write_bytes(b"q,a\n")
        datasets = MagicMock()
        datasets.create = MagicMock(
            return_value=DatasetCreateResponse(
                dataset_id="ds-orphan",
                status="pending",
                upload_instructions=UploadInstructions(method="PUT", s3_key="k", url=_S3_URL),
            )
        )

        with patch("adaption.lib.upload.put_to_s3", side_effect=KeyboardInterrupt):
            with pytest.raises(KeyboardInterrupt):
                do_upload_file(datasets, MagicMock(), path)

        datasets.delete.assert_called_once_with("ds-orphan")

    async def test_async_deletes_the_dataset_when_cancelled_mid_put(self, tmp_path: pathlib.Path) -> None:
        path = tmp_path / "qa.csv"
        path.write_bytes(b"q,a\n")
        datasets = MagicMock()
        datasets.create = AsyncMock(
            return_value=DatasetCreateResponse(
                dataset_id="ds-orphan",
                status="pending",
                upload_instructions=UploadInstructions(method="PUT", s3_key="k", url=_S3_URL),
            )
        )
        datasets.delete = AsyncMock()
        put_started = asyncio.Event()

        async def hang(*_: Any) -> None:
            put_started.set()
            await asyncio.Event().wait()

        with patch("adaption.lib.upload.async_put_to_s3", side_effect=hang):
            task = asyncio.ensure_future(async_do_upload_file(datasets, MagicMock(), path))
            await put_started.wait()
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task

        datasets.delete.assert_awaited_once_with("ds-orphan")


_S3_URL = "https://s3.example.com/x"


def _s3_response(status_code: int) -> httpx.Response:
    return httpx.Response(status_code, request=httpx.Request("PUT", _S3_URL))


class TestPutToS3:
    def test_retries_a_transport_error(self) -> None:
        put = MagicMock(side_effect=[httpx.ConnectTimeout("handshake"), _s3_response(200)])
        with patch("adaption.lib.upload.httpx.put", put), patch("adaption.lib.upload.time.sleep") as sleep:
            put_to_s3(_S3_URL, b"data")
        assert put.call_count == 2
        sleep.assert_called_once_with(1.0)

    def test_retries_a_server_error(self) -> None:
        put = MagicMock(side_effect=[_s3_response(503), _s3_response(200)])
        with patch("adaption.lib.upload.httpx.put", put), patch("adaption.lib.upload.time.sleep"):
            put_to_s3(_S3_URL, b"data")
        assert put.call_count == 2

    def test_does_not_retry_a_client_error(self) -> None:
        put = MagicMock(return_value=_s3_response(403))
        with patch("adaption.lib.upload.httpx.put", put), patch("adaption.lib.upload.time.sleep"):
            with pytest.raises(httpx.HTTPStatusError):
                put_to_s3(_S3_URL, b"data")
        put.assert_called_once()

    def test_gives_up_after_the_last_attempt(self) -> None:
        put = MagicMock(side_effect=httpx.ConnectTimeout("handshake"))
        with patch("adaption.lib.upload.httpx.put", put), patch("adaption.lib.upload.time.sleep") as sleep:
            with pytest.raises(httpx.ConnectTimeout):
                put_to_s3(_S3_URL, b"data")
        assert put.call_count == 3
        assert [c.args[0] for c in sleep.call_args_list] == [1.0, 2.0]

    async def test_async_retries_a_transport_error(self) -> None:
        put = AsyncMock(side_effect=[httpx.ConnectTimeout("handshake"), _s3_response(200)])
        with patch("adaption.lib.upload.httpx.AsyncClient.put", put), patch(
            "adaption.lib.upload.asyncio.sleep", new=AsyncMock()
        ):
            await async_put_to_s3(_S3_URL, b"data")
        assert put.call_count == 2

    def test_streams_the_full_body_with_its_length_on_every_attempt(self) -> None:
        content = b"x" * (S3_PUT_CHUNK_SIZE * 2 + 7)
        statuses = iter([503, 200])
        seen: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            assert request.read() == content
            seen.append(request)
            return httpx.Response(next(statuses))

        def put(url: str, **kwargs: Any) -> httpx.Response:
            with httpx.Client(transport=httpx.MockTransport(handler)) as client:
                return client.put(url, **kwargs)

        with patch("adaption.lib.upload.httpx.put", put), patch("adaption.lib.upload.time.sleep"):
            put_to_s3(_S3_URL, content)

        assert len(seen) == 2
        for request in seen:
            assert request.headers["Content-Length"] == str(len(content))
            assert "Transfer-Encoding" not in request.headers
            assert request.extensions["timeout"] == S3_PUT_TIMEOUT.as_dict()

    async def test_async_streams_the_full_body_with_its_length(self) -> None:
        content = b"x" * (S3_PUT_CHUNK_SIZE + 7)
        seen: list[httpx.Request] = []

        async def handler(request: httpx.Request) -> httpx.Response:
            assert await request.aread() == content
            seen.append(request)
            return httpx.Response(200)

        real_client = httpx.AsyncClient

        def client(**kwargs: Any) -> httpx.AsyncClient:
            return real_client(transport=httpx.MockTransport(handler), **kwargs)

        with patch("adaption.lib.upload.httpx.AsyncClient", client):
            await async_put_to_s3(_S3_URL, content)

        assert len(seen) == 1
        assert seen[0].headers["Content-Length"] == str(len(content))
        assert "Transfer-Encoding" not in seen[0].headers
        assert seen[0].extensions["timeout"] == S3_PUT_TIMEOUT.as_dict()


def _dataset(row_count: int | None) -> Dataset:
    return Dataset(
        dataset_id="ds-1",
        status="succeeded",
        created_at=datetime(2026, 1, 1),
        updated_at=datetime(2026, 1, 1),
        row_count=row_count,
    )


class _FakeDatasets(DatasetsHelpersMixin):
    """The mixin with stand-ins for the generated methods it calls."""

    def __init__(self, row_count: int | None = 1000) -> None:
        self.augment = MagicMock(return_value="augmented")
        self.translate = MagicMock(return_value="translated")
        self.localize = MagicMock(return_value="localized")
        self.get = MagicMock(return_value=_dataset(row_count))
        self.get_status = MagicMock()
        self.get_evaluation = MagicMock()


class _AsyncFakeDatasets(AsyncDatasetsHelpersMixin):
    """The async mixin with stand-ins for the generated methods it calls."""

    def __init__(self, row_count: int | None = 1000) -> None:
        self.augment = AsyncMock(return_value="augmented")
        self.translate = AsyncMock(return_value="translated")
        self.localize = AsyncMock(return_value="localized")
        self.get = AsyncMock(return_value=_dataset(row_count))
        self.get_status = AsyncMock()
        self.get_evaluation = AsyncMock()


class TestSampleRateFor:
    def test_splits_rows_across_targets(self) -> None:
        assert _sample_rate_for(500, 1000, 2) == 0.25

    def test_single_target_uses_whole_dataset(self) -> None:
        assert _sample_rate_for(1000, 1000, 1) == 1.0

    def test_rejects_more_rows_than_reachable(self) -> None:
        with pytest.raises(ValueError, match="the most is 2000"):
            _sample_rate_for(2001, 1000, 2)

    def test_rejects_fewer_rows_than_the_minimum(self) -> None:
        with pytest.raises(ValueError, match="the fewest is 20"):
            _sample_rate_for(5, 1000, 2)


class TestExpand:
    def test_retrieval_without_rows_omits_the_count(self) -> None:
        datasets = _FakeDatasets()
        assert datasets.expand("ds-1") == "augmented"
        assert datasets.augment.call_args.kwargs["domain_rows"] is omit
        datasets.get.assert_not_called()

    def test_retrieval_passes_rows_and_training_type(self) -> None:
        datasets = _FakeDatasets()
        datasets.expand("ds-1", rows=5000, training_type="preference_pairs", estimate=True)
        kwargs = datasets.augment.call_args.kwargs
        assert kwargs["domain_rows"] == 5000
        assert kwargs["training_type"] == "preference_pairs"
        assert kwargs["estimate"] is True

    def test_translate_dispatch(self) -> None:
        datasets = _FakeDatasets(row_count=1000)
        assert datasets.expand("ds-1", rows=500, languages=["fr", "de"]) == "translated"
        assert datasets.translate.call_args.args == ("ds-1",)
        kwargs = datasets.translate.call_args.kwargs
        assert kwargs["sample_rate"] == 0.25
        assert kwargs["languages"] == ["fr", "de"]
        datasets.localize.assert_not_called()

    def test_localize_dispatch(self) -> None:
        datasets = _FakeDatasets(row_count=1000)
        pairs: list[Pair] = [{"country": "FR", "language": "fr"}, {"country": "CA", "language": "en"}]
        assert datasets.expand("ds-1", rows=500, pairs=iter(pairs)) == "localized"
        kwargs = datasets.localize.call_args.kwargs
        assert kwargs["sample_rate"] == 0.25
        assert kwargs["pairs"] == pairs
        datasets.translate.assert_not_called()

    def test_idempotency_key_reaches_translate(self) -> None:
        datasets = _FakeDatasets()
        datasets.expand("ds-1", rows=500, languages=["fr", "de"], idempotency_key="key-1")
        assert datasets.translate.call_args.kwargs["idempotency_key"] == "key-1"

    def test_rejects_languages_and_pairs_together(self) -> None:
        with pytest.raises(ValueError, match="not both"):
            pair: Pair = {"country": "FR", "language": "fr"}
            _FakeDatasets().expand("ds-1", rows=500, languages=["fr"], pairs=[pair])

    def test_rejects_missing_rows(self) -> None:
        with pytest.raises(ValueError, match="rows is required"):
            _FakeDatasets().expand("ds-1", languages=["fr"])

    def test_rejects_training_type_with_languages(self) -> None:
        with pytest.raises(ValueError, match="retrieval only"):
            _FakeDatasets().expand("ds-1", rows=500, languages=["fr"], training_type="instruction_dataset")

    def test_rejects_empty_languages(self) -> None:
        with pytest.raises(ValueError, match="at least one language"):
            _FakeDatasets().expand("ds-1", rows=500, languages=[])

    def test_rejects_more_rows_than_reachable(self) -> None:
        with pytest.raises(ValueError, match="the most is 2000"):
            _FakeDatasets(row_count=1000).expand("ds-1", rows=2001, languages=["fr", "de"])

    def test_rejects_fewer_rows_than_the_minimum(self) -> None:
        with pytest.raises(ValueError, match="the fewest is 20"):
            _FakeDatasets(row_count=1000).expand("ds-1", rows=5, languages=["fr", "de"])

    def test_rejects_dataset_without_a_row_count(self) -> None:
        with pytest.raises(ValueError, match="no row count yet"):
            _FakeDatasets(row_count=None).expand("ds-1", rows=500, languages=["fr"])

    async def test_async_translate_dispatch(self) -> None:
        datasets = _AsyncFakeDatasets(row_count=1000)
        assert await datasets.expand("ds-1", rows=500, languages=["fr", "de"]) == "translated"
        assert datasets.translate.call_args.kwargs["sample_rate"] == 0.25


class TestWaitForCompletion:
    def test_awaiting_input_is_terminal(self) -> None:
        datasets = _FakeDatasets()
        datasets.get_status.side_effect = [_status("pending"), _status("awaiting_input")]
        with patch("adaption.lib.polling.time.sleep"):
            result = datasets.wait_for_completion("ds-1", initial_interval=1.0)
        assert result.status == "awaiting_input"
        assert datasets.get_status.call_count == 2

    def test_polls_through_running_until_succeeded(self) -> None:
        datasets = _FakeDatasets()
        datasets.get_status.side_effect = [_status("running"), _status("running"), _status("succeeded")]
        with patch("adaption.lib.polling.time.sleep"):
            result = datasets.wait_for_completion("ds-1", initial_interval=1.0)
        assert result.status == "succeeded"
        assert datasets.get_status.call_count == 3

    def test_awaiting_input_is_not_terminal_for_generic_polling(self) -> None:
        get_status = MagicMock(side_effect=[_status("awaiting_input"), _status("succeeded")])
        with patch("adaption.lib.polling.time.sleep"):
            result = poll_until_terminal(get_status, "ds-1", initial_interval=1.0)
        assert result.status == "succeeded"

    async def test_async_awaiting_input_is_terminal(self) -> None:
        datasets = _AsyncFakeDatasets()
        datasets.get_status.side_effect = [_status("pending"), _status("awaiting_input")]
        with patch("asyncio.sleep", new=AsyncMock()):
            result = await datasets.wait_for_completion("ds-1", initial_interval=1.0)
        assert result.status == "awaiting_input"
        assert datasets.get_status.call_count == 2


def _evaluation(status: EvaluationStatus) -> DatasetGetEvaluationResponse:
    return DatasetGetEvaluationResponse(dataset_id="ds-1", status=status)


class TestWaitForEvaluation:
    """Evaluation adds `skipped` as terminal, which neither datasets nor training return."""

    def test_skipped_is_terminal(self) -> None:
        datasets = _FakeDatasets()
        datasets.get_evaluation.return_value = _evaluation("skipped")
        result = datasets.wait_for_evaluation("ds-1")
        assert result.status == "skipped"
        datasets.get_evaluation.assert_called_once_with("ds-1")

    def test_polls_until_succeeded(self) -> None:
        datasets = _FakeDatasets()
        datasets.get_evaluation.side_effect = [_evaluation("pending"), _evaluation("running"), _evaluation("succeeded")]
        with patch("adaption.lib.polling.time.sleep"):
            result = datasets.wait_for_evaluation("ds-1", initial_interval=1.0)
        assert result.status == "succeeded"
        assert datasets.get_evaluation.call_count == 3

    def test_timeout_raises_dataset_timeout(self) -> None:
        datasets = _FakeDatasets()
        datasets.get_evaluation.return_value = _evaluation("running")
        with patch("adaption.lib.polling.time.sleep"):
            with patch("adaption.lib.polling.time.monotonic", side_effect=[0.0, 0.5, 1.5]):
                with pytest.raises(DatasetTimeout, match="Dataset ds-1 did not complete"):
                    datasets.wait_for_evaluation("ds-1", timeout=1.0, initial_interval=0.5)

    async def test_async_skipped_is_terminal(self) -> None:
        datasets = _AsyncFakeDatasets()
        datasets.get_evaluation.side_effect = [_evaluation("running"), _evaluation("skipped")]
        with patch("asyncio.sleep", new=AsyncMock()):
            result = await datasets.wait_for_evaluation("ds-1", initial_interval=1.0)
        assert result.status == "skipped"
        assert datasets.get_evaluation.call_count == 2
