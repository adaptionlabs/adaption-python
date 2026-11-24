# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import httpx
import pytest
from respx import MockRouter

from adaption import Adaption, AsyncAdaption
from tests.utils import assert_matches_type
from adaption.types import (
    Dataset,
    DatasetRunResponse,
    DatasetListResponse,
    DatasetAdaptResponse,
    DatasetCreateResponse,
    DatasetDeleteResponse,
    DatasetInventResponse,
    DatasetAugmentResponse,
    DatasetPublishResponse,
    DatasetLocalizeResponse,
    DatasetGetStatusResponse,
    DatasetTranslateResponse,
    DatasetGetEvaluationResponse,
    DatasetInventDomainsResponse,
    DatasetGetExportLinksResponse,
    DatasetExtendTrajectoriesResponse,
    DatasetGetBestLaunchConfigResponse,
    DatasetLaunchPreprocessingResponse,
    DatasetGetPreprocessingCreditsResponse,
)
from adaption._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from adaption.pagination import SyncCursor, AsyncCursor

# pyright: reportDeprecated=false

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDatasets:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Adaption) -> None:
        dataset = client.datasets.create(
            source={},
        )
        assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.create(
            source={
                "url": "https://huggingface.co/datasets/owner/name",
                "files": ["train.csv"],
                "sheet_names": ["Sheet1", "Sales"],
                "sheet_name": "Sheet1",
                "access": "oauth",
                "name": "sales-data.csv",
                "file_format": "csv",
                "processing_mode": "raw",
                "column_mapping": {
                    "prompt": "question",
                    "completion": "answer",
                    "chosen": "chosen",
                    "rejected": "rejected",
                    "reasoning_trace": "thinking",
                    "context": ["article_body"],
                },
            },
        )
        assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.create(
            source={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.create(
            source={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Adaption) -> None:
        dataset = client.datasets.list()
        assert_matches_type(SyncCursor[DatasetListResponse], dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.list(
            limit=0,
            cursor="cursor",
            status="status",
            q="q",
            created_after="created_after",
            created_before="created_before",
            sort="sort",
            sort_direction="sort_direction",
            created_by_user_id="created_by_user_id",
            type="type",
        )
        assert_matches_type(SyncCursor[DatasetListResponse], dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(SyncCursor[DatasetListResponse], dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(SyncCursor[DatasetListResponse], dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Adaption) -> None:
        dataset = client.datasets.delete(
            "dataset_id",
        )
        assert_matches_type(DatasetDeleteResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.delete(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetDeleteResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.delete(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetDeleteResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_adapt(self, client: Adaption) -> None:
        dataset = client.datasets.adapt(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_adapt_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.adapt(
            dataset_id="dataset_id",
            column_mapping={
                "prompt": "instruction",
                "completion": "response",
                "chat": "messages",
                "context": ["context"],
                "universal_prompt": "Reframe the following passage as a clear, factual question.",
                "image": "image_column",
            },
            recipe_specification={
                "version": "2026-04",
                "recipes": {
                    "prompt_rephrase": True,
                    "deduplication": True,
                    "reasoning_traces": False,
                },
            },
            job_specification={
                "max_rows": 1,
                "idempotency_key": "idempotency_key",
            },
            brand_controls={
                "length": "concise",
                "safety_categories": ["harassment", "hate"],
                "hallucination_mitigation": True,
                "blueprint": "All generated text must be written exclusively in Brazilian Portuguese (pt-BR).",
            },
            training_type="instruction_dataset",
            estimate=True,
            translate={
                "languages": ["es", "fr"],
                "sample_rate": 0.25,
            },
            localize={
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
            expand={
                "similar_rows": 500,
                "domain_rows": 3000,
                "general_rows": 1000,
            },
            language_expansion={
                "type": "translate",
                "languages": ["es", "fr"],
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
        )
        assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_adapt(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.adapt(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_adapt(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.adapt(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_adapt(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.adapt(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_augment(self, client: Adaption) -> None:
        dataset = client.datasets.augment(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_augment_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.augment(
            dataset_id="dataset_id",
            domain_rows=3000,
            general_rows=1000,
            similar_rows=500,
            fill_to_recommended=True,
            training_type="instruction_dataset",
            estimate=True,
            idempotency_key="idempotency_key",
        )
        assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_augment(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.augment(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_augment(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.augment(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_augment(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.augment(
                dataset_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_download(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        dataset = client.datasets.download(
            dataset_id="dataset_id",
        )
        assert dataset.is_closed
        assert dataset.json() == {"foo": "bar"}
        assert cast(Any, dataset.is_closed) is True
        assert isinstance(dataset, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_download_with_all_params(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        dataset = client.datasets.download(
            dataset_id="dataset_id",
            file_format="csv",
        )
        assert dataset.is_closed
        assert dataset.json() == {"foo": "bar"}
        assert cast(Any, dataset.is_closed) is True
        assert isinstance(dataset, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_download(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        dataset = client.datasets.with_raw_response.download(
            dataset_id="dataset_id",
        )

        assert dataset.is_closed is True
        assert dataset.http_request.headers.get("X-Stainless-Lang") == "python"
        assert dataset.json() == {"foo": "bar"}
        assert isinstance(dataset, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_download(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.datasets.with_streaming_response.download(
            dataset_id="dataset_id",
        ) as dataset:
            assert not dataset.is_closed
            assert dataset.http_request.headers.get("X-Stainless-Lang") == "python"

            assert dataset.json() == {"foo": "bar"}
            assert cast(Any, dataset.is_closed) is True
            assert isinstance(dataset, StreamedBinaryAPIResponse)

        assert cast(Any, dataset.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_download(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.download(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extend_trajectories(self, client: Adaption) -> None:
        dataset = client.datasets.extend_trajectories(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_extend_trajectories_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.extend_trajectories(
            dataset_id="dataset_id",
            column_mapping={
                "chat": "messages",
                "prompt": "prompt",
                "completion": "response",
            },
            job_specification={
                "max_rows": 1,
                "idempotency_key": "idempotency_key",
            },
            estimate=True,
        )
        assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_extend_trajectories(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.extend_trajectories(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_extend_trajectories(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.extend_trajectories(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_extend_trajectories(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.extend_trajectories(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Adaption) -> None:
        dataset = client.datasets.get(
            "dataset_id",
        )
        assert_matches_type(Dataset, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.get(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(Dataset, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.get(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(Dataset, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.get(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_best_launch_config(self, client: Adaption) -> None:
        dataset = client.datasets.get_best_launch_config(
            "dataset_id",
        )
        assert_matches_type(DatasetGetBestLaunchConfigResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_best_launch_config(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.get_best_launch_config(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetGetBestLaunchConfigResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_best_launch_config(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.get_best_launch_config(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetGetBestLaunchConfigResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_best_launch_config(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.get_best_launch_config(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_evaluation(self, client: Adaption) -> None:
        dataset = client.datasets.get_evaluation(
            "dataset_id",
        )
        assert_matches_type(DatasetGetEvaluationResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_evaluation(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.get_evaluation(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetGetEvaluationResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_evaluation(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.get_evaluation(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetGetEvaluationResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_evaluation(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.get_evaluation(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_export_links(self, client: Adaption) -> None:
        dataset = client.datasets.get_export_links(
            "dataset_id",
        )
        assert_matches_type(DatasetGetExportLinksResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_export_links(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.get_export_links(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetGetExportLinksResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_export_links(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.get_export_links(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetGetExportLinksResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_export_links(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.get_export_links(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_preprocessing_credits(self, client: Adaption) -> None:
        dataset = client.datasets.get_preprocessing_credits(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_preprocessing_credits_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.get_preprocessing_credits(
            dataset_id="dataset_id",
            pages_to_process=1,
            documents_to_process=1,
        )
        assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_preprocessing_credits(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.get_preprocessing_credits(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_preprocessing_credits(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.get_preprocessing_credits(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_preprocessing_credits(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.get_preprocessing_credits(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get_status(self, client: Adaption) -> None:
        dataset = client.datasets.get_status(
            "dataset_id",
        )
        assert_matches_type(DatasetGetStatusResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get_status(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.get_status(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetGetStatusResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get_status(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.get_status(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetGetStatusResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get_status(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.get_status(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_invent(self, client: Adaption) -> None:
        dataset = client.datasets.invent(
            rows=1000,
        )
        assert_matches_type(DatasetInventResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_invent_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.invent(
            name="Medical Q&A dataset",
            training_type="instruction_dataset",
            domains=["medical", "personal_finance"],
            subdomains=["medical.symptoms_diagnosis", "medical.preventive_care"],
            rows=1000,
            translate={
                "languages": ["es", "fr"],
                "sample_rate": 0.25,
            },
            localize={
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
            language_expansion={
                "type": "translate",
                "languages": ["es", "fr"],
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
            dataset_prompt="Patient-facing answers to cardiology questions, plain language, no jargon",
            prompt="prompt",
            estimate=True,
            idempotency_key="idempotency_key",
        )
        assert_matches_type(DatasetInventResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_invent(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.invent(
            rows=1000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetInventResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_invent(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.invent(
            rows=1000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetInventResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_invent_domains(self, client: Adaption) -> None:
        dataset = client.datasets.invent_domains()
        assert_matches_type(DatasetInventDomainsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_invent_domains(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.invent_domains()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetInventDomainsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_invent_domains(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.invent_domains() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetInventDomainsResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_launch_preprocessing(self, client: Adaption) -> None:
        dataset = client.datasets.launch_preprocessing(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_launch_preprocessing_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.launch_preprocessing(
            dataset_id="dataset_id",
            pages_to_process=1,
            documents_to_process=1,
            preprocessing_mode="per_document",
        )
        assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_launch_preprocessing(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.launch_preprocessing(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_launch_preprocessing(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.launch_preprocessing(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_launch_preprocessing(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.launch_preprocessing(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_localize(self, client: Adaption) -> None:
        dataset = client.datasets.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        )
        assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_localize_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            estimate=True,
            idempotency_key="idempotency_key",
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        )
        assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_localize(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_localize(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_localize(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.localize(
                dataset_id="",
                sample_rate=0.25,
                pairs=[
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_publish(self, client: Adaption) -> None:
        dataset = client.datasets.publish(
            dataset_id="dataset_id",
            target="huggingface",
        )
        assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_publish_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.publish(
            dataset_id="dataset_id",
            target="huggingface",
            target_spec={
                "repo_name": "bar",
                "private": "bar",
            },
        )
        assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_publish(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.publish(
            dataset_id="dataset_id",
            target="huggingface",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_publish(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.publish(
            dataset_id="dataset_id",
            target="huggingface",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_publish(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.publish(
                dataset_id="",
                target="huggingface",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_run(self, client: Adaption) -> None:
        with pytest.warns(DeprecationWarning):
            dataset = client.datasets.run(
                dataset_id="dataset_id",
            )

        assert_matches_type(DatasetRunResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_run_with_all_params(self, client: Adaption) -> None:
        with pytest.warns(DeprecationWarning):
            dataset = client.datasets.run(
                dataset_id="dataset_id",
                column_mapping={
                    "prompt": "instruction",
                    "completion": "response",
                    "chat": "messages",
                    "context": ["context"],
                    "universal_prompt": "Reframe the following passage as a clear, factual question.",
                    "image": "image_column",
                },
                recipe_specification={
                    "version": "2026-04",
                    "recipes": {
                        "prompt_rephrase": True,
                        "deduplication": True,
                        "reasoning_traces": False,
                    },
                },
                job_specification={
                    "max_rows": 1,
                    "idempotency_key": "idempotency_key",
                },
                brand_controls={
                    "length": "concise",
                    "safety_categories": ["harassment", "hate"],
                    "hallucination_mitigation": True,
                    "blueprint": "All generated text must be written exclusively in Brazilian Portuguese (pt-BR).",
                },
                training_type="instruction_dataset",
                estimate=True,
                translate={
                    "languages": ["es", "fr"],
                    "sample_rate": 0.25,
                },
                localize={
                    "pairs": [
                        {
                            "country": "ES",
                            "language": "ca",
                        }
                    ],
                    "sample_rate": 0.25,
                },
                expand={
                    "similar_rows": 500,
                    "domain_rows": 3000,
                    "general_rows": 1000,
                },
                language_expansion={
                    "type": "translate",
                    "languages": ["es", "fr"],
                    "pairs": [
                        {
                            "country": "ES",
                            "language": "ca",
                        }
                    ],
                    "sample_rate": 0.25,
                },
            )

        assert_matches_type(DatasetRunResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_run(self, client: Adaption) -> None:
        with pytest.warns(DeprecationWarning):
            response = client.datasets.with_raw_response.run(
                dataset_id="dataset_id",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetRunResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_run(self, client: Adaption) -> None:
        with pytest.warns(DeprecationWarning):
            with client.datasets.with_streaming_response.run(
                dataset_id="dataset_id",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                dataset = response.parse()
                assert_matches_type(DatasetRunResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_run(self, client: Adaption) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
                client.datasets.with_raw_response.run(
                    dataset_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_translate(self, client: Adaption) -> None:
        dataset = client.datasets.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            languages=["es", "fr"],
        )
        assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_translate_with_all_params(self, client: Adaption) -> None:
        dataset = client.datasets.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            estimate=True,
            idempotency_key="idempotency_key",
            languages=["es", "fr"],
        )
        assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_translate(self, client: Adaption) -> None:
        response = client.datasets.with_raw_response.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            languages=["es", "fr"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = response.parse()
        assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_translate(self, client: Adaption) -> None:
        with client.datasets.with_streaming_response.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            languages=["es", "fr"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = response.parse()
            assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_translate(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.with_raw_response.translate(
                dataset_id="",
                sample_rate=0.25,
                languages=["es", "fr"],
            )


class TestAsyncDatasets:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.create(
            source={},
        )
        assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.create(
            source={
                "url": "https://huggingface.co/datasets/owner/name",
                "files": ["train.csv"],
                "sheet_names": ["Sheet1", "Sales"],
                "sheet_name": "Sheet1",
                "access": "oauth",
                "name": "sales-data.csv",
                "file_format": "csv",
                "processing_mode": "raw",
                "column_mapping": {
                    "prompt": "question",
                    "completion": "answer",
                    "chosen": "chosen",
                    "rejected": "rejected",
                    "reasoning_trace": "thinking",
                    "context": ["article_body"],
                },
            },
        )
        assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.create(
            source={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.create(
            source={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetCreateResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.list()
        assert_matches_type(AsyncCursor[DatasetListResponse], dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.list(
            limit=0,
            cursor="cursor",
            status="status",
            q="q",
            created_after="created_after",
            created_before="created_before",
            sort="sort",
            sort_direction="sort_direction",
            created_by_user_id="created_by_user_id",
            type="type",
        )
        assert_matches_type(AsyncCursor[DatasetListResponse], dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(AsyncCursor[DatasetListResponse], dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(AsyncCursor[DatasetListResponse], dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.delete(
            "dataset_id",
        )
        assert_matches_type(DatasetDeleteResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.delete(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetDeleteResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.delete(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetDeleteResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_adapt(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.adapt(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_adapt_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.adapt(
            dataset_id="dataset_id",
            column_mapping={
                "prompt": "instruction",
                "completion": "response",
                "chat": "messages",
                "context": ["context"],
                "universal_prompt": "Reframe the following passage as a clear, factual question.",
                "image": "image_column",
            },
            recipe_specification={
                "version": "2026-04",
                "recipes": {
                    "prompt_rephrase": True,
                    "deduplication": True,
                    "reasoning_traces": False,
                },
            },
            job_specification={
                "max_rows": 1,
                "idempotency_key": "idempotency_key",
            },
            brand_controls={
                "length": "concise",
                "safety_categories": ["harassment", "hate"],
                "hallucination_mitigation": True,
                "blueprint": "All generated text must be written exclusively in Brazilian Portuguese (pt-BR).",
            },
            training_type="instruction_dataset",
            estimate=True,
            translate={
                "languages": ["es", "fr"],
                "sample_rate": 0.25,
            },
            localize={
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
            expand={
                "similar_rows": 500,
                "domain_rows": 3000,
                "general_rows": 1000,
            },
            language_expansion={
                "type": "translate",
                "languages": ["es", "fr"],
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
        )
        assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_adapt(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.adapt(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_adapt(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.adapt(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetAdaptResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_adapt(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.adapt(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_augment(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.augment(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_augment_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.augment(
            dataset_id="dataset_id",
            domain_rows=3000,
            general_rows=1000,
            similar_rows=500,
            fill_to_recommended=True,
            training_type="instruction_dataset",
            estimate=True,
            idempotency_key="idempotency_key",
        )
        assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_augment(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.augment(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_augment(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.augment(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetAugmentResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_augment(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.augment(
                dataset_id="",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_download(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        dataset = await async_client.datasets.download(
            dataset_id="dataset_id",
        )
        assert dataset.is_closed
        assert await dataset.json() == {"foo": "bar"}
        assert cast(Any, dataset.is_closed) is True
        assert isinstance(dataset, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_download_with_all_params(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        dataset = await async_client.datasets.download(
            dataset_id="dataset_id",
            file_format="csv",
        )
        assert dataset.is_closed
        assert await dataset.json() == {"foo": "bar"}
        assert cast(Any, dataset.is_closed) is True
        assert isinstance(dataset, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_download(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        dataset = await async_client.datasets.with_raw_response.download(
            dataset_id="dataset_id",
        )

        assert dataset.is_closed is True
        assert dataset.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await dataset.json() == {"foo": "bar"}
        assert isinstance(dataset, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_download(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/datasets/dataset_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.datasets.with_streaming_response.download(
            dataset_id="dataset_id",
        ) as dataset:
            assert not dataset.is_closed
            assert dataset.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await dataset.json() == {"foo": "bar"}
            assert cast(Any, dataset.is_closed) is True
            assert isinstance(dataset, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, dataset.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_download(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.download(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extend_trajectories(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.extend_trajectories(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_extend_trajectories_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.extend_trajectories(
            dataset_id="dataset_id",
            column_mapping={
                "chat": "messages",
                "prompt": "prompt",
                "completion": "response",
            },
            job_specification={
                "max_rows": 1,
                "idempotency_key": "idempotency_key",
            },
            estimate=True,
        )
        assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_extend_trajectories(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.extend_trajectories(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_extend_trajectories(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.extend_trajectories(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetExtendTrajectoriesResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_extend_trajectories(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.extend_trajectories(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get(
            "dataset_id",
        )
        assert_matches_type(Dataset, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.get(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(Dataset, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.get(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(Dataset, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.get(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_best_launch_config(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get_best_launch_config(
            "dataset_id",
        )
        assert_matches_type(DatasetGetBestLaunchConfigResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_best_launch_config(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.get_best_launch_config(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetGetBestLaunchConfigResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_best_launch_config(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.get_best_launch_config(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetGetBestLaunchConfigResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_best_launch_config(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.get_best_launch_config(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_evaluation(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get_evaluation(
            "dataset_id",
        )
        assert_matches_type(DatasetGetEvaluationResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_evaluation(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.get_evaluation(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetGetEvaluationResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_evaluation(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.get_evaluation(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetGetEvaluationResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_evaluation(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.get_evaluation(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_export_links(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get_export_links(
            "dataset_id",
        )
        assert_matches_type(DatasetGetExportLinksResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_export_links(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.get_export_links(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetGetExportLinksResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_export_links(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.get_export_links(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetGetExportLinksResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_export_links(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.get_export_links(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_preprocessing_credits(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get_preprocessing_credits(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_preprocessing_credits_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get_preprocessing_credits(
            dataset_id="dataset_id",
            pages_to_process=1,
            documents_to_process=1,
        )
        assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_preprocessing_credits(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.get_preprocessing_credits(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_preprocessing_credits(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.get_preprocessing_credits(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetGetPreprocessingCreditsResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_preprocessing_credits(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.get_preprocessing_credits(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get_status(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.get_status(
            "dataset_id",
        )
        assert_matches_type(DatasetGetStatusResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get_status(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.get_status(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetGetStatusResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get_status(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.get_status(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetGetStatusResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get_status(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.get_status(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_invent(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.invent(
            rows=1000,
        )
        assert_matches_type(DatasetInventResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_invent_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.invent(
            name="Medical Q&A dataset",
            training_type="instruction_dataset",
            domains=["medical", "personal_finance"],
            subdomains=["medical.symptoms_diagnosis", "medical.preventive_care"],
            rows=1000,
            translate={
                "languages": ["es", "fr"],
                "sample_rate": 0.25,
            },
            localize={
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
            language_expansion={
                "type": "translate",
                "languages": ["es", "fr"],
                "pairs": [
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
                "sample_rate": 0.25,
            },
            dataset_prompt="Patient-facing answers to cardiology questions, plain language, no jargon",
            prompt="prompt",
            estimate=True,
            idempotency_key="idempotency_key",
        )
        assert_matches_type(DatasetInventResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_invent(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.invent(
            rows=1000,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetInventResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_invent(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.invent(
            rows=1000,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetInventResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_invent_domains(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.invent_domains()
        assert_matches_type(DatasetInventDomainsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_invent_domains(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.invent_domains()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetInventDomainsResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_invent_domains(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.invent_domains() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetInventDomainsResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_launch_preprocessing(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.launch_preprocessing(
            dataset_id="dataset_id",
        )
        assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_launch_preprocessing_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.launch_preprocessing(
            dataset_id="dataset_id",
            pages_to_process=1,
            documents_to_process=1,
            preprocessing_mode="per_document",
        )
        assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_launch_preprocessing(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.launch_preprocessing(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_launch_preprocessing(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.launch_preprocessing(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetLaunchPreprocessingResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_launch_preprocessing(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.launch_preprocessing(
                dataset_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_localize(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        )
        assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_localize_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            estimate=True,
            idempotency_key="idempotency_key",
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        )
        assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_localize(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_localize(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.localize(
            dataset_id="dataset_id",
            sample_rate=0.25,
            pairs=[
                {
                    "country": "ES",
                    "language": "ca",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetLocalizeResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_localize(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.localize(
                dataset_id="",
                sample_rate=0.25,
                pairs=[
                    {
                        "country": "ES",
                        "language": "ca",
                    }
                ],
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_publish(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.publish(
            dataset_id="dataset_id",
            target="huggingface",
        )
        assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_publish_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.publish(
            dataset_id="dataset_id",
            target="huggingface",
            target_spec={
                "repo_name": "bar",
                "private": "bar",
            },
        )
        assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_publish(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.publish(
            dataset_id="dataset_id",
            target="huggingface",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_publish(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.publish(
            dataset_id="dataset_id",
            target="huggingface",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetPublishResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_publish(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.publish(
                dataset_id="",
                target="huggingface",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_run(self, async_client: AsyncAdaption) -> None:
        with pytest.warns(DeprecationWarning):
            dataset = await async_client.datasets.run(
                dataset_id="dataset_id",
            )

        assert_matches_type(DatasetRunResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_run_with_all_params(self, async_client: AsyncAdaption) -> None:
        with pytest.warns(DeprecationWarning):
            dataset = await async_client.datasets.run(
                dataset_id="dataset_id",
                column_mapping={
                    "prompt": "instruction",
                    "completion": "response",
                    "chat": "messages",
                    "context": ["context"],
                    "universal_prompt": "Reframe the following passage as a clear, factual question.",
                    "image": "image_column",
                },
                recipe_specification={
                    "version": "2026-04",
                    "recipes": {
                        "prompt_rephrase": True,
                        "deduplication": True,
                        "reasoning_traces": False,
                    },
                },
                job_specification={
                    "max_rows": 1,
                    "idempotency_key": "idempotency_key",
                },
                brand_controls={
                    "length": "concise",
                    "safety_categories": ["harassment", "hate"],
                    "hallucination_mitigation": True,
                    "blueprint": "All generated text must be written exclusively in Brazilian Portuguese (pt-BR).",
                },
                training_type="instruction_dataset",
                estimate=True,
                translate={
                    "languages": ["es", "fr"],
                    "sample_rate": 0.25,
                },
                localize={
                    "pairs": [
                        {
                            "country": "ES",
                            "language": "ca",
                        }
                    ],
                    "sample_rate": 0.25,
                },
                expand={
                    "similar_rows": 500,
                    "domain_rows": 3000,
                    "general_rows": 1000,
                },
                language_expansion={
                    "type": "translate",
                    "languages": ["es", "fr"],
                    "pairs": [
                        {
                            "country": "ES",
                            "language": "ca",
                        }
                    ],
                    "sample_rate": 0.25,
                },
            )

        assert_matches_type(DatasetRunResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_run(self, async_client: AsyncAdaption) -> None:
        with pytest.warns(DeprecationWarning):
            response = await async_client.datasets.with_raw_response.run(
                dataset_id="dataset_id",
            )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetRunResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_run(self, async_client: AsyncAdaption) -> None:
        with pytest.warns(DeprecationWarning):
            async with async_client.datasets.with_streaming_response.run(
                dataset_id="dataset_id",
            ) as response:
                assert not response.is_closed
                assert response.http_request.headers.get("X-Stainless-Lang") == "python"

                dataset = await response.parse()
                assert_matches_type(DatasetRunResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_run(self, async_client: AsyncAdaption) -> None:
        with pytest.warns(DeprecationWarning):
            with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
                await async_client.datasets.with_raw_response.run(
                    dataset_id="",
                )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_translate(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            languages=["es", "fr"],
        )
        assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_translate_with_all_params(self, async_client: AsyncAdaption) -> None:
        dataset = await async_client.datasets.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            estimate=True,
            idempotency_key="idempotency_key",
            languages=["es", "fr"],
        )
        assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_translate(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.with_raw_response.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            languages=["es", "fr"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        dataset = await response.parse()
        assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_translate(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.with_streaming_response.translate(
            dataset_id="dataset_id",
            sample_rate=0.25,
            languages=["es", "fr"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            dataset = await response.parse()
            assert_matches_type(DatasetTranslateResponse, dataset, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_translate(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.with_raw_response.translate(
                dataset_id="",
                sample_rate=0.25,
                languages=["es", "fr"],
            )
