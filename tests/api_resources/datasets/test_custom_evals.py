# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from adaption import Adaption, AsyncAdaption
from tests.utils import assert_matches_type
from adaption.types.datasets import CustomEval, CustomEvalListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCustomEvals:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Adaption) -> None:
        custom_eval = client.datasets.custom_evals.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
        )
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Adaption) -> None:
        custom_eval = client.datasets.custom_evals.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
            name="name",
        )
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Adaption) -> None:
        response = client.datasets.custom_evals.with_raw_response.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        custom_eval = response.parse()
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Adaption) -> None:
        with client.datasets.custom_evals.with_streaming_response.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            custom_eval = response.parse()
            assert_matches_type(CustomEval, custom_eval, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_create(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.custom_evals.with_raw_response.create(
                dataset_id="",
                judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Adaption) -> None:
        custom_eval = client.datasets.custom_evals.list(
            "dataset_id",
        )
        assert_matches_type(CustomEvalListResponse, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Adaption) -> None:
        response = client.datasets.custom_evals.with_raw_response.list(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        custom_eval = response.parse()
        assert_matches_type(CustomEvalListResponse, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Adaption) -> None:
        with client.datasets.custom_evals.with_streaming_response.list(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            custom_eval = response.parse()
            assert_matches_type(CustomEvalListResponse, custom_eval, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.custom_evals.with_raw_response.list(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_get(self, client: Adaption) -> None:
        custom_eval = client.datasets.custom_evals.get(
            custom_eval_id="custom_eval_id",
            dataset_id="dataset_id",
        )
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_get(self, client: Adaption) -> None:
        response = client.datasets.custom_evals.with_raw_response.get(
            custom_eval_id="custom_eval_id",
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        custom_eval = response.parse()
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_get(self, client: Adaption) -> None:
        with client.datasets.custom_evals.with_streaming_response.get(
            custom_eval_id="custom_eval_id",
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            custom_eval = response.parse()
            assert_matches_type(CustomEval, custom_eval, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_get(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            client.datasets.custom_evals.with_raw_response.get(
                custom_eval_id="custom_eval_id",
                dataset_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `custom_eval_id` but received ''"):
            client.datasets.custom_evals.with_raw_response.get(
                custom_eval_id="",
                dataset_id="dataset_id",
            )


class TestAsyncCustomEvals:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncAdaption) -> None:
        custom_eval = await async_client.datasets.custom_evals.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
        )
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncAdaption) -> None:
        custom_eval = await async_client.datasets.custom_evals.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
            name="name",
        )
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.custom_evals.with_raw_response.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        custom_eval = await response.parse()
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.custom_evals.with_streaming_response.create(
            dataset_id="dataset_id",
            judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            custom_eval = await response.parse()
            assert_matches_type(CustomEval, custom_eval, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_create(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.custom_evals.with_raw_response.create(
                dataset_id="",
                judge_prompt="Rate how factually accurate the response is, from 0 (fabricated) to 10 (fully supported).",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncAdaption) -> None:
        custom_eval = await async_client.datasets.custom_evals.list(
            "dataset_id",
        )
        assert_matches_type(CustomEvalListResponse, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.custom_evals.with_raw_response.list(
            "dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        custom_eval = await response.parse()
        assert_matches_type(CustomEvalListResponse, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.custom_evals.with_streaming_response.list(
            "dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            custom_eval = await response.parse()
            assert_matches_type(CustomEvalListResponse, custom_eval, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.custom_evals.with_raw_response.list(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_get(self, async_client: AsyncAdaption) -> None:
        custom_eval = await async_client.datasets.custom_evals.get(
            custom_eval_id="custom_eval_id",
            dataset_id="dataset_id",
        )
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_get(self, async_client: AsyncAdaption) -> None:
        response = await async_client.datasets.custom_evals.with_raw_response.get(
            custom_eval_id="custom_eval_id",
            dataset_id="dataset_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        custom_eval = await response.parse()
        assert_matches_type(CustomEval, custom_eval, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_get(self, async_client: AsyncAdaption) -> None:
        async with async_client.datasets.custom_evals.with_streaming_response.get(
            custom_eval_id="custom_eval_id",
            dataset_id="dataset_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            custom_eval = await response.parse()
            assert_matches_type(CustomEval, custom_eval, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_get(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `dataset_id` but received ''"):
            await async_client.datasets.custom_evals.with_raw_response.get(
                custom_eval_id="custom_eval_id",
                dataset_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `custom_eval_id` but received ''"):
            await async_client.datasets.custom_evals.with_raw_response.get(
                custom_eval_id="",
                dataset_id="dataset_id",
            )
