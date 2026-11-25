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
    AutoscientistRun,
    AutoscientistListModelsResponse,
    AutoscientistRecommendHyperparamsResponse,
)
from adaption._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from adaption.pagination import SyncCursorRuns, AsyncCursorRuns

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAutoscientist:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.create(
            dataset_id="dataset_id",
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.create(
            dataset_id="dataset_id",
            model="model",
            warm_start={
                "hf_repo": "acme/qwen3.5-4b-legal",
                "revision": "revision",
            },
            training_method="instruction",
            data_format="chat",
            column_mapping={
                "prompt": "prompt",
                "completion": "completion",
                "reasoning_trace": "reasoning_trace",
                "chosen": "chosen",
                "rejected": "rejected",
            },
            hyperparams={
                "training_type": "lora",
                "n_epochs": 1,
                "learning_rate": 0.00005,
                "batch_size": "max",
                "lora_r": 8,
                "lora_alpha": 0,
                "lora_dropout": 0,
                "lora_trainable_modules": "q_proj,v_proj",
                "lr_scheduler_type": "linear",
                "min_lr_ratio": 0.1,
                "scheduler_num_cycles": 0.5,
                "warmup_ratio": 0.03,
                "max_grad_norm": 2,
                "weight_decay": 0,
                "train_on_inputs": False,
                "dpo_beta": 0.1,
                "dpo_normalize_logratios_by_length": True,
                "rpo_alpha": 0,
                "simpo_gamma": 0,
            },
            augmentation_domain_rows=0,
            augmentation_general_rows=0,
            idempotency_key="idempotency_key",
            voucher="voucher",
            max_iterations=1,
            target_win_rate=0.75,
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Adaption) -> None:
        response = client.autoscientist.with_raw_response.create(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = response.parse()
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Adaption) -> None:
        with client.autoscientist.with_streaming_response.create(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = response.parse()
            assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.list()
        assert_matches_type(SyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.list(
            limit=0,
            cursor="cursor",
            dataset_id="dataset_id",
        )
        assert_matches_type(SyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Adaption) -> None:
        response = client.autoscientist.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = response.parse()
        assert_matches_type(SyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Adaption) -> None:
        with client.autoscientist.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = response.parse()
            assert_matches_type(SyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.cancel(
            "experiment_id",
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel(self, client: Adaption) -> None:
        response = client.autoscientist.with_raw_response.cancel(
            "experiment_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = response.parse()
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel(self, client: Adaption) -> None:
        with client.autoscientist.with_streaming_response.cancel(
            "experiment_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = response.parse()
            assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_cancel(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `experiment_id` but received ''"):
            client.autoscientist.with_raw_response.cancel(
                "",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_download(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/autoscientist/experiment_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        autoscientist = client.autoscientist.download(
            "experiment_id",
        )
        assert autoscientist.is_closed
        assert autoscientist.json() == {"foo": "bar"}
        assert cast(Any, autoscientist.is_closed) is True
        assert isinstance(autoscientist, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_download(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/autoscientist/experiment_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        autoscientist = client.autoscientist.with_raw_response.download(
            "experiment_id",
        )

        assert autoscientist.is_closed is True
        assert autoscientist.http_request.headers.get("X-Stainless-Lang") == "python"
        assert autoscientist.json() == {"foo": "bar"}
        assert isinstance(autoscientist, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_download(self, client: Adaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/autoscientist/experiment_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.autoscientist.with_streaming_response.download(
            "experiment_id",
        ) as autoscientist:
            assert not autoscientist.is_closed
            assert autoscientist.http_request.headers.get("X-Stainless-Lang") == "python"

            assert autoscientist.json() == {"foo": "bar"}
            assert cast(Any, autoscientist.is_closed) is True
            assert isinstance(autoscientist, StreamedBinaryAPIResponse)

        assert cast(Any, autoscientist.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_download(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `experiment_id` but received ''"):
            client.autoscientist.with_raw_response.download(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.get(
            "experiment_id",
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Adaption) -> None:
        response = client.autoscientist.with_raw_response.get(
            "experiment_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = response.parse()
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Adaption) -> None:
        with client.autoscientist.with_streaming_response.get(
            "experiment_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = response.parse()
            assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `experiment_id` but received ''"):
            client.autoscientist.with_raw_response.get(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_models(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.list_models()
        assert_matches_type(AutoscientistListModelsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_models(self, client: Adaption) -> None:
        response = client.autoscientist.with_raw_response.list_models()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = response.parse()
        assert_matches_type(AutoscientistListModelsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_models(self, client: Adaption) -> None:
        with client.autoscientist.with_streaming_response.list_models() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = response.parse()
            assert_matches_type(AutoscientistListModelsResponse, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_recommend_hyperparams(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.recommend_hyperparams(
            dataset_id="dataset_id",
        )
        assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_recommend_hyperparams_with_all_params(self, client: Adaption) -> None:
        autoscientist = client.autoscientist.recommend_hyperparams(
            dataset_id="dataset_id",
            model="model",
            augmentation_domain_rows=0,
            augmentation_general_rows=0,
        )
        assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_recommend_hyperparams(self, client: Adaption) -> None:
        response = client.autoscientist.with_raw_response.recommend_hyperparams(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = response.parse()
        assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_recommend_hyperparams(self, client: Adaption) -> None:
        with client.autoscientist.with_streaming_response.recommend_hyperparams(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = response.parse()
            assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAutoscientist:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.create(
            dataset_id="dataset_id",
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.create(
            dataset_id="dataset_id",
            model="model",
            warm_start={
                "hf_repo": "acme/qwen3.5-4b-legal",
                "revision": "revision",
            },
            training_method="instruction",
            data_format="chat",
            column_mapping={
                "prompt": "prompt",
                "completion": "completion",
                "reasoning_trace": "reasoning_trace",
                "chosen": "chosen",
                "rejected": "rejected",
            },
            hyperparams={
                "training_type": "lora",
                "n_epochs": 1,
                "learning_rate": 0.00005,
                "batch_size": "max",
                "lora_r": 8,
                "lora_alpha": 0,
                "lora_dropout": 0,
                "lora_trainable_modules": "q_proj,v_proj",
                "lr_scheduler_type": "linear",
                "min_lr_ratio": 0.1,
                "scheduler_num_cycles": 0.5,
                "warmup_ratio": 0.03,
                "max_grad_norm": 2,
                "weight_decay": 0,
                "train_on_inputs": False,
                "dpo_beta": 0.1,
                "dpo_normalize_logratios_by_length": True,
                "rpo_alpha": 0,
                "simpo_gamma": 0,
            },
            augmentation_domain_rows=0,
            augmentation_general_rows=0,
            idempotency_key="idempotency_key",
            voucher="voucher",
            max_iterations=1,
            target_win_rate=0.75,
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncAdaption) -> None:
        response = await async_client.autoscientist.with_raw_response.create(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = await response.parse()
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncAdaption) -> None:
        async with async_client.autoscientist.with_streaming_response.create(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = await response.parse()
            assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.list()
        assert_matches_type(AsyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.list(
            limit=0,
            cursor="cursor",
            dataset_id="dataset_id",
        )
        assert_matches_type(AsyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncAdaption) -> None:
        response = await async_client.autoscientist.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = await response.parse()
        assert_matches_type(AsyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncAdaption) -> None:
        async with async_client.autoscientist.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = await response.parse()
            assert_matches_type(AsyncCursorRuns[AutoscientistRun], autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.cancel(
            "experiment_id",
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncAdaption) -> None:
        response = await async_client.autoscientist.with_raw_response.cancel(
            "experiment_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = await response.parse()
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncAdaption) -> None:
        async with async_client.autoscientist.with_streaming_response.cancel(
            "experiment_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = await response.parse()
            assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_cancel(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `experiment_id` but received ''"):
            await async_client.autoscientist.with_raw_response.cancel(
                "",
            )

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_download(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/autoscientist/experiment_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        autoscientist = await async_client.autoscientist.download(
            "experiment_id",
        )
        assert autoscientist.is_closed
        assert await autoscientist.json() == {"foo": "bar"}
        assert cast(Any, autoscientist.is_closed) is True
        assert isinstance(autoscientist, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_download(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/autoscientist/experiment_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        autoscientist = await async_client.autoscientist.with_raw_response.download(
            "experiment_id",
        )

        assert autoscientist.is_closed is True
        assert autoscientist.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await autoscientist.json() == {"foo": "bar"}
        assert isinstance(autoscientist, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_download(self, async_client: AsyncAdaption, respx_mock: MockRouter) -> None:
        respx_mock.get("/api/v1/autoscientist/experiment_id/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.autoscientist.with_streaming_response.download(
            "experiment_id",
        ) as autoscientist:
            assert not autoscientist.is_closed
            assert autoscientist.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await autoscientist.json() == {"foo": "bar"}
            assert cast(Any, autoscientist.is_closed) is True
            assert isinstance(autoscientist, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, autoscientist.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_download(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `experiment_id` but received ''"):
            await async_client.autoscientist.with_raw_response.download(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.get(
            "experiment_id",
        )
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncAdaption) -> None:
        response = await async_client.autoscientist.with_raw_response.get(
            "experiment_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = await response.parse()
        assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncAdaption) -> None:
        async with async_client.autoscientist.with_streaming_response.get(
            "experiment_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = await response.parse()
            assert_matches_type(AutoscientistRun, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `experiment_id` but received ''"):
            await async_client.autoscientist.with_raw_response.get(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_models(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.list_models()
        assert_matches_type(AutoscientistListModelsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_models(self, async_client: AsyncAdaption) -> None:
        response = await async_client.autoscientist.with_raw_response.list_models()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = await response.parse()
        assert_matches_type(AutoscientistListModelsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_models(self, async_client: AsyncAdaption) -> None:
        async with async_client.autoscientist.with_streaming_response.list_models() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = await response.parse()
            assert_matches_type(AutoscientistListModelsResponse, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_recommend_hyperparams(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.recommend_hyperparams(
            dataset_id="dataset_id",
        )
        assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_recommend_hyperparams_with_all_params(self, async_client: AsyncAdaption) -> None:
        autoscientist = await async_client.autoscientist.recommend_hyperparams(
            dataset_id="dataset_id",
            model="model",
            augmentation_domain_rows=0,
            augmentation_general_rows=0,
        )
        assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_recommend_hyperparams(self, async_client: AsyncAdaption) -> None:
        response = await async_client.autoscientist.with_raw_response.recommend_hyperparams(
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        autoscientist = await response.parse()
        assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_recommend_hyperparams(self, async_client: AsyncAdaption) -> None:
        async with async_client.autoscientist.with_streaming_response.recommend_hyperparams(
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            autoscientist = await response.parse()
            assert_matches_type(AutoscientistRecommendHyperparamsResponse, autoscientist, path=["response"])

        assert cast(Any, response.is_closed) is True
