# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from adaption import Adaption, AsyncAdaption
from tests.utils import assert_matches_type
from adaption.types import Response, ResponseDeleteResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestResponses:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_1(self, client: Adaption) -> None:
        response = client.responses.create(
            model="qwen3.5-397b",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Adaption) -> None:
        response = client.responses.create(
            x_organization_id="X-Organization-Id",
            traceparent="traceparent",
            model="qwen3.5-397b",
            input="Explain why the sky appears blue.",
            instructions="Answer clearly and concisely.",
            agentic_memory=True,
            self_improvement=True,
            max_output_tokens=1024,
            temperature=0.7,
            stream=False,
            tools=[
                {
                    "type": "mcp",
                    "server_label": "slack",
                    "authorization": "authorization",
                    "server_url": "https://mcp.example.com/mcp",
                    "server_description": "server_description",
                    "allowed_tools": ["string"],
                    "require_approval": "always",
                }
            ],
            max_tool_calls=8,
            store=False,
            previous_response_id="previous_response_id",
            background=False,
            tool_choice="auto",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_1(self, client: Adaption) -> None:
        http_response = client.responses.with_raw_response.create(
            model="qwen3.5-397b",
        )

        assert http_response.is_closed is True
        assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"
        response = http_response.parse()
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_1(self, client: Adaption) -> None:
        with client.responses.with_streaming_response.create(
            model="qwen3.5-397b",
        ) as http_response:
            assert not http_response.is_closed
            assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"

            response = http_response.parse()
            assert_matches_type(Response, response, path=["response"])

        assert cast(Any, http_response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_2(self, client: Adaption) -> None:
        response_stream = client.responses.create(
            model="qwen3.5-397b",
            stream=True,
        )
        response_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Adaption) -> None:
        response_stream = client.responses.create(
            x_organization_id="X-Organization-Id",
            traceparent="traceparent",
            model="qwen3.5-397b",
            input="Explain why the sky appears blue.",
            instructions="Answer clearly and concisely.",
            agentic_memory=True,
            self_improvement=True,
            max_output_tokens=1024,
            temperature=0.7,
            stream=True,
            tools=[
                {
                    "type": "mcp",
                    "server_label": "slack",
                    "authorization": "authorization",
                    "server_url": "https://mcp.example.com/mcp",
                    "server_description": "server_description",
                    "allowed_tools": ["string"],
                    "require_approval": "always",
                }
            ],
            max_tool_calls=8,
            store=False,
            previous_response_id="previous_response_id",
            background=False,
            tool_choice="auto",
        )
        response_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_2(self, client: Adaption) -> None:
        response = client.responses.with_raw_response.create(
            model="qwen3.5-397b",
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = response.parse()
        stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_2(self, client: Adaption) -> None:
        with client.responses.with_streaming_response.create(
            model="qwen3.5-397b",
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = response.parse()
            stream.close()

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Adaption) -> None:
        response = client.responses.retrieve(
            response_id="resp_123",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Adaption) -> None:
        response = client.responses.retrieve(
            response_id="resp_123",
            x_organization_id="X-Organization-Id",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Adaption) -> None:
        http_response = client.responses.with_raw_response.retrieve(
            response_id="resp_123",
        )

        assert http_response.is_closed is True
        assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"
        response = http_response.parse()
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Adaption) -> None:
        with client.responses.with_streaming_response.retrieve(
            response_id="resp_123",
        ) as http_response:
            assert not http_response.is_closed
            assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"

            response = http_response.parse()
            assert_matches_type(Response, response, path=["response"])

        assert cast(Any, http_response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `response_id` but received ''"):
            client.responses.with_raw_response.retrieve(
                response_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Adaption) -> None:
        response = client.responses.delete(
            response_id="resp_123",
        )
        assert_matches_type(ResponseDeleteResponse, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Adaption) -> None:
        response = client.responses.delete(
            response_id="resp_123",
            x_organization_id="X-Organization-Id",
        )
        assert_matches_type(ResponseDeleteResponse, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Adaption) -> None:
        http_response = client.responses.with_raw_response.delete(
            response_id="resp_123",
        )

        assert http_response.is_closed is True
        assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"
        response = http_response.parse()
        assert_matches_type(ResponseDeleteResponse, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Adaption) -> None:
        with client.responses.with_streaming_response.delete(
            response_id="resp_123",
        ) as http_response:
            assert not http_response.is_closed
            assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"

            response = http_response.parse()
            assert_matches_type(ResponseDeleteResponse, response, path=["response"])

        assert cast(Any, http_response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Adaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `response_id` but received ''"):
            client.responses.with_raw_response.delete(
                response_id="",
            )


class TestAsyncResponses:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.create(
            model="qwen3.5-397b",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.create(
            x_organization_id="X-Organization-Id",
            traceparent="traceparent",
            model="qwen3.5-397b",
            input="Explain why the sky appears blue.",
            instructions="Answer clearly and concisely.",
            agentic_memory=True,
            self_improvement=True,
            max_output_tokens=1024,
            temperature=0.7,
            stream=False,
            tools=[
                {
                    "type": "mcp",
                    "server_label": "slack",
                    "authorization": "authorization",
                    "server_url": "https://mcp.example.com/mcp",
                    "server_description": "server_description",
                    "allowed_tools": ["string"],
                    "require_approval": "always",
                }
            ],
            max_tool_calls=8,
            store=False,
            previous_response_id="previous_response_id",
            background=False,
            tool_choice="auto",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncAdaption) -> None:
        http_response = await async_client.responses.with_raw_response.create(
            model="qwen3.5-397b",
        )

        assert http_response.is_closed is True
        assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"
        response = await http_response.parse()
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncAdaption) -> None:
        async with async_client.responses.with_streaming_response.create(
            model="qwen3.5-397b",
        ) as http_response:
            assert not http_response.is_closed
            assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"

            response = await http_response.parse()
            assert_matches_type(Response, response, path=["response"])

        assert cast(Any, http_response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncAdaption) -> None:
        response_stream = await async_client.responses.create(
            model="qwen3.5-397b",
            stream=True,
        )
        await response_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncAdaption) -> None:
        response_stream = await async_client.responses.create(
            x_organization_id="X-Organization-Id",
            traceparent="traceparent",
            model="qwen3.5-397b",
            input="Explain why the sky appears blue.",
            instructions="Answer clearly and concisely.",
            agentic_memory=True,
            self_improvement=True,
            max_output_tokens=1024,
            temperature=0.7,
            stream=True,
            tools=[
                {
                    "type": "mcp",
                    "server_label": "slack",
                    "authorization": "authorization",
                    "server_url": "https://mcp.example.com/mcp",
                    "server_description": "server_description",
                    "allowed_tools": ["string"],
                    "require_approval": "always",
                }
            ],
            max_tool_calls=8,
            store=False,
            previous_response_id="previous_response_id",
            background=False,
            tool_choice="auto",
        )
        await response_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.with_raw_response.create(
            model="qwen3.5-397b",
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = await response.parse()
        await stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncAdaption) -> None:
        async with async_client.responses.with_streaming_response.create(
            model="qwen3.5-397b",
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = await response.parse()
            await stream.close()

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.retrieve(
            response_id="resp_123",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.retrieve(
            response_id="resp_123",
            x_organization_id="X-Organization-Id",
        )
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncAdaption) -> None:
        http_response = await async_client.responses.with_raw_response.retrieve(
            response_id="resp_123",
        )

        assert http_response.is_closed is True
        assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"
        response = await http_response.parse()
        assert_matches_type(Response, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncAdaption) -> None:
        async with async_client.responses.with_streaming_response.retrieve(
            response_id="resp_123",
        ) as http_response:
            assert not http_response.is_closed
            assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"

            response = await http_response.parse()
            assert_matches_type(Response, response, path=["response"])

        assert cast(Any, http_response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `response_id` but received ''"):
            await async_client.responses.with_raw_response.retrieve(
                response_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.delete(
            response_id="resp_123",
        )
        assert_matches_type(ResponseDeleteResponse, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncAdaption) -> None:
        response = await async_client.responses.delete(
            response_id="resp_123",
            x_organization_id="X-Organization-Id",
        )
        assert_matches_type(ResponseDeleteResponse, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncAdaption) -> None:
        http_response = await async_client.responses.with_raw_response.delete(
            response_id="resp_123",
        )

        assert http_response.is_closed is True
        assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"
        response = await http_response.parse()
        assert_matches_type(ResponseDeleteResponse, response, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncAdaption) -> None:
        async with async_client.responses.with_streaming_response.delete(
            response_id="resp_123",
        ) as http_response:
            assert not http_response.is_closed
            assert http_response.http_request.headers.get("X-Stainless-Lang") == "python"

            response = await http_response.parse()
            assert_matches_type(ResponseDeleteResponse, response, path=["response"])

        assert cast(Any, http_response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncAdaption) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `response_id` but received ''"):
            await async_client.responses.with_raw_response.delete(
                response_id="",
            )
