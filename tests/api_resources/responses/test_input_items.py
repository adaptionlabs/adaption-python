# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from adaption import Adaption, AsyncAdaption
from tests.utils import assert_matches_type
from adaption.pagination import SyncCursorAfter, AsyncCursorAfter
from adaption.types.responses import InputItemListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestInputItems:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Adaption) -> None:
        input_item = client.responses.input_items.list(
            response_id="resp_123",
        )
        assert_matches_type(SyncCursorAfter[InputItemListResponse], input_item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Adaption) -> None:
        input_item = client.responses.input_items.list(
            response_id="resp_123",
            x_organization_id="X-Organization-Id",
            order="asc",
            limit=1,
            after="msg_123",
        )
        assert_matches_type(SyncCursorAfter[InputItemListResponse], input_item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Adaption) -> None:
        response = client.responses.input_items.with_raw_response.list(
            response_id="resp_123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        input_item = response.parse()
        assert_matches_type(SyncCursorAfter[InputItemListResponse], input_item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Adaption) -> None:
        with client.responses.input_items.with_streaming_response.list(
            response_id="resp_123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            input_item = response.parse()
            assert_matches_type(SyncCursorAfter[InputItemListResponse], input_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_list(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `response_id` but received ''"):
            client.responses.input_items.with_raw_response.list(
                response_id="",
            )


class TestAsyncInputItems:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncAdaption) -> None:
        input_item = await async_client.responses.input_items.list(
            response_id="resp_123",
        )
        assert_matches_type(AsyncCursorAfter[InputItemListResponse], input_item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncAdaption) -> None:
        input_item = await async_client.responses.input_items.list(
            response_id="resp_123",
            x_organization_id="X-Organization-Id",
            order="asc",
            limit=1,
            after="msg_123",
        )
        assert_matches_type(AsyncCursorAfter[InputItemListResponse], input_item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.input_items.with_raw_response.list(
            response_id="resp_123",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        input_item = await response.parse()
        assert_matches_type(AsyncCursorAfter[InputItemListResponse], input_item, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncAdaption) -> None:
        async with async_client.responses.input_items.with_streaming_response.list(
            response_id="resp_123",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            input_item = await response.parse()
            assert_matches_type(AsyncCursorAfter[InputItemListResponse], input_item, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_list(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `response_id` but received ''"):
            await async_client.responses.input_items.with_raw_response.list(
                response_id="",
            )
