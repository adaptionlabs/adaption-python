# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from adaption import Adaption, AsyncAdaption
from tests.utils import assert_matches_type
from adaption.types.datasets import (
    UploadCompleteResponse,
    UploadInitiateResponse,
    UploadCompleteByIDResponse,
    UploadCompleteBatchResponse,
    UploadInitiateBatchResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestUpload:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_complete(self, client: Adaption) -> None:
        upload = client.datasets.upload.complete(
            s3_key="uploads/550e8400-e29b-41d4-a716-446655440000/my-training-data.csv",
            name="my-training-data",
            file_format="csv",
            file_size_bytes=1048576,
        )
        assert_matches_type(UploadCompleteResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_complete(self, client: Adaption) -> None:
        response = client.datasets.upload.with_raw_response.complete(
            s3_key="uploads/550e8400-e29b-41d4-a716-446655440000/my-training-data.csv",
            name="my-training-data",
            file_format="csv",
            file_size_bytes=1048576,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(UploadCompleteResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_complete(self, client: Adaption) -> None:
        with client.datasets.upload.with_streaming_response.complete(
            s3_key="uploads/550e8400-e29b-41d4-a716-446655440000/my-training-data.csv",
            name="my-training-data",
            file_format="csv",
            file_size_bytes=1048576,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(UploadCompleteResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_complete_batch(self, client: Adaption) -> None:
        upload = client.datasets.upload.complete_batch(
            dataset_id="dataset_id",
            files=[
                {
                    "s3_key": "s3_key",
                    "file_name": "file_name",
                    "file_format": "csv",
                    "file_size_bytes": 0,
                }
            ],
        )
        assert_matches_type(UploadCompleteBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_complete_batch(self, client: Adaption) -> None:
        response = client.datasets.upload.with_raw_response.complete_batch(
            dataset_id="dataset_id",
            files=[
                {
                    "s3_key": "s3_key",
                    "file_name": "file_name",
                    "file_format": "csv",
                    "file_size_bytes": 0,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(UploadCompleteBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_complete_batch(self, client: Adaption) -> None:
        with client.datasets.upload.with_streaming_response.complete_batch(
            dataset_id="dataset_id",
            files=[
                {
                    "s3_key": "s3_key",
                    "file_name": "file_name",
                    "file_format": "csv",
                    "file_size_bytes": 0,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(UploadCompleteBatchResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_complete_by_id(self, client: Adaption) -> None:
        upload = client.datasets.upload.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
        )
        assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_complete_by_id_with_all_params(self, client: Adaption) -> None:
        upload = client.datasets.upload.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
            sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )
        assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_complete_by_id(self, client: Adaption) -> None:
        response = client.datasets.upload.with_raw_response.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_complete_by_id(self, client: Adaption) -> None:
        with client.datasets.upload.with_streaming_response.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_complete_by_id(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.upload.with_raw_response.complete_by_id(
                dataset_id="",
                file_size_bytes=1048576,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_initiate(self, client: Adaption) -> None:
        upload = client.datasets.upload.initiate(
            name="my-training-data",
            file_format="csv",
        )
        assert_matches_type(UploadInitiateResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_initiate(self, client: Adaption) -> None:
        response = client.datasets.upload.with_raw_response.initiate(
            name="my-training-data",
            file_format="csv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(UploadInitiateResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_initiate(self, client: Adaption) -> None:
        with client.datasets.upload.with_streaming_response.initiate(
            name="my-training-data",
            file_format="csv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(UploadInitiateResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_initiate_batch(self, client: Adaption) -> None:
        upload = client.datasets.upload.initiate_batch(
            name="my-document-dataset",
            files=[
                {
                    "file_name": "report.pdf",
                    "file_format": "pdf",
                    "file_size_bytes": 1048576,
                }
            ],
        )
        assert_matches_type(UploadInitiateBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_initiate_batch(self, client: Adaption) -> None:
        response = client.datasets.upload.with_raw_response.initiate_batch(
            name="my-document-dataset",
            files=[
                {
                    "file_name": "report.pdf",
                    "file_format": "pdf",
                    "file_size_bytes": 1048576,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = response.parse()
        assert_matches_type(UploadInitiateBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_initiate_batch(self, client: Adaption) -> None:
        with client.datasets.upload.with_streaming_response.initiate_batch(
            name="my-document-dataset",
            files=[
                {
                    "file_name": "report.pdf",
                    "file_format": "pdf",
                    "file_size_bytes": 1048576,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = response.parse()
            assert_matches_type(UploadInitiateBatchResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncUpload:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_complete(self, async_client: AsyncAdaption) -> None:
        upload = await async_client.datasets.upload.complete(
            s3_key="uploads/550e8400-e29b-41d4-a716-446655440000/my-training-data.csv",
            name="my-training-data",
            file_format="csv",
            file_size_bytes=1048576,
        )
        assert_matches_type(UploadCompleteResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_complete(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.upload.with_raw_response.complete(
            s3_key="uploads/550e8400-e29b-41d4-a716-446655440000/my-training-data.csv",
            name="my-training-data",
            file_format="csv",
            file_size_bytes=1048576,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(UploadCompleteResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_complete(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.upload.with_streaming_response.complete(
            s3_key="uploads/550e8400-e29b-41d4-a716-446655440000/my-training-data.csv",
            name="my-training-data",
            file_format="csv",
            file_size_bytes=1048576,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(UploadCompleteResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_complete_batch(self, async_client: AsyncAdaption) -> None:
        upload = await async_client.datasets.upload.complete_batch(
            dataset_id="dataset_id",
            files=[
                {
                    "s3_key": "s3_key",
                    "file_name": "file_name",
                    "file_format": "csv",
                    "file_size_bytes": 0,
                }
            ],
        )
        assert_matches_type(UploadCompleteBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_complete_batch(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.upload.with_raw_response.complete_batch(
            dataset_id="dataset_id",
            files=[
                {
                    "s3_key": "s3_key",
                    "file_name": "file_name",
                    "file_format": "csv",
                    "file_size_bytes": 0,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(UploadCompleteBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_complete_batch(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.upload.with_streaming_response.complete_batch(
            dataset_id="dataset_id",
            files=[
                {
                    "s3_key": "s3_key",
                    "file_name": "file_name",
                    "file_format": "csv",
                    "file_size_bytes": 0,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(UploadCompleteBatchResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_complete_by_id(self, async_client: AsyncAdaption) -> None:
        upload = await async_client.datasets.upload.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
        )
        assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_complete_by_id_with_all_params(self, async_client: AsyncAdaption) -> None:
        upload = await async_client.datasets.upload.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
            sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )
        assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_complete_by_id(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.upload.with_raw_response.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_complete_by_id(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.upload.with_streaming_response.complete_by_id(
            dataset_id="dataset_id",
            file_size_bytes=1048576,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(UploadCompleteByIDResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_complete_by_id(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.upload.with_raw_response.complete_by_id(
                dataset_id="",
                file_size_bytes=1048576,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_initiate(self, async_client: AsyncAdaption) -> None:
        upload = await async_client.datasets.upload.initiate(
            name="my-training-data",
            file_format="csv",
        )
        assert_matches_type(UploadInitiateResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_initiate(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.upload.with_raw_response.initiate(
            name="my-training-data",
            file_format="csv",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(UploadInitiateResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_initiate(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.upload.with_streaming_response.initiate(
            name="my-training-data",
            file_format="csv",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(UploadInitiateResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_initiate_batch(self, async_client: AsyncAdaption) -> None:
        upload = await async_client.datasets.upload.initiate_batch(
            name="my-document-dataset",
            files=[
                {
                    "file_name": "report.pdf",
                    "file_format": "pdf",
                    "file_size_bytes": 1048576,
                }
            ],
        )
        assert_matches_type(UploadInitiateBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_initiate_batch(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.upload.with_raw_response.initiate_batch(
            name="my-document-dataset",
            files=[
                {
                    "file_name": "report.pdf",
                    "file_format": "pdf",
                    "file_size_bytes": 1048576,
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        upload = await response.parse()
        assert_matches_type(UploadInitiateBatchResponse, upload, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_initiate_batch(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.upload.with_streaming_response.initiate_batch(
            name="my-document-dataset",
            files=[
                {
                    "file_name": "report.pdf",
                    "file_format": "pdf",
                    "file_size_bytes": 1048576,
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            upload = await response.parse()
            assert_matches_type(UploadInitiateBatchResponse, upload, path=["response"])

        assert cast(Any, response.is_closed) is True
