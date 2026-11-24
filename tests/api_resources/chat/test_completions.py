# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from adaption import Adaption, AsyncAdaption
from tests.utils import assert_matches_type
from adaption.types.chat import ChatCompletion

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCompletions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_1(self, client: Adaption) -> None:
        completion = client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
        )
        assert_matches_type(ChatCompletion, completion, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: Adaption) -> None:
        completion = client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                    "name": "name",
                }
            ],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                        "strict": True,
                    },
                }
            ],
            tool_choice="none",
            parallel_tool_calls=True,
            response_format={
                "type": "text",
                "json_schema": {
                    "name": "name",
                    "description": "description",
                    "schema": {"foo": "bar"},
                    "strict": True,
                },
            },
            reasoning_effort="none",
            stream=False,
            stream_options={"include_usage": True},
            max_tokens=1,
            max_completion_tokens=1,
            temperature=0,
            top_p=0,
            frequency_penalty=-2,
            presence_penalty=-2,
            seed=0,
            stop="x",
            metadata={"foo": "string"},
            user="user",
            safety_identifier="safety_identifier",
            store=True,
        )
        assert_matches_type(ChatCompletion, completion, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_1(self, client: Adaption) -> None:
        response = client.chat.completions.with_raw_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        completion = response.parse()
        assert_matches_type(ChatCompletion, completion, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_1(self, client: Adaption) -> None:
        with client.chat.completions.with_streaming_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            completion = response.parse()
            assert_matches_type(ChatCompletion, completion, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_overload_2(self, client: Adaption) -> None:
        completion_stream = client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
            stream=True,
        )
        completion_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: Adaption) -> None:
        completion_stream = client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                    "name": "name",
                }
            ],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                        "strict": True,
                    },
                }
            ],
            tool_choice="none",
            parallel_tool_calls=True,
            response_format={
                "type": "text",
                "json_schema": {
                    "name": "name",
                    "description": "description",
                    "schema": {"foo": "bar"},
                    "strict": True,
                },
            },
            reasoning_effort="none",
            stream=True,
            stream_options={"include_usage": True},
            max_tokens=1,
            max_completion_tokens=1,
            temperature=0,
            top_p=0,
            frequency_penalty=-2,
            presence_penalty=-2,
            seed=0,
            stop="x",
            metadata={"foo": "string"},
            user="user",
            safety_identifier="safety_identifier",
            store=True,
        )
        completion_stream.response.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_overload_2(self, client: Adaption) -> None:
        response = client.chat.completions.with_raw_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = response.parse()
        stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_overload_2(self, client: Adaption) -> None:
        with client.chat.completions.with_streaming_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = response.parse()
            stream.close()

        assert cast(Any, response.is_closed) is True


class TestAsyncCompletions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncAdaption) -> None:
        completion = await async_client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
        )
        assert_matches_type(ChatCompletion, completion, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncAdaption) -> None:
        completion = await async_client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                    "name": "name",
                }
            ],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                        "strict": True,
                    },
                }
            ],
            tool_choice="none",
            parallel_tool_calls=True,
            response_format={
                "type": "text",
                "json_schema": {
                    "name": "name",
                    "description": "description",
                    "schema": {"foo": "bar"},
                    "strict": True,
                },
            },
            reasoning_effort="none",
            stream=False,
            stream_options={"include_usage": True},
            max_tokens=1,
            max_completion_tokens=1,
            temperature=0,
            top_p=0,
            frequency_penalty=-2,
            presence_penalty=-2,
            seed=0,
            stop="x",
            metadata={"foo": "string"},
            user="user",
            safety_identifier="safety_identifier",
            store=True,
        )
        assert_matches_type(ChatCompletion, completion, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncAdaption) -> None:
        response = await async_client.chat.completions.with_raw_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        completion = await response.parse()
        assert_matches_type(ChatCompletion, completion, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncAdaption) -> None:
        async with async_client.chat.completions.with_streaming_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            completion = await response.parse()
            assert_matches_type(ChatCompletion, completion, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncAdaption) -> None:
        completion_stream = await async_client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
            stream=True,
        )
        await completion_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncAdaption) -> None:
        completion_stream = await async_client.chat.completions.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                    "name": "name",
                }
            ],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "name",
                        "description": "description",
                        "parameters": {"foo": "bar"},
                        "strict": True,
                    },
                }
            ],
            tool_choice="none",
            parallel_tool_calls=True,
            response_format={
                "type": "text",
                "json_schema": {
                    "name": "name",
                    "description": "description",
                    "schema": {"foo": "bar"},
                    "strict": True,
                },
            },
            reasoning_effort="none",
            stream=True,
            stream_options={"include_usage": True},
            max_tokens=1,
            max_completion_tokens=1,
            temperature=0,
            top_p=0,
            frequency_penalty=-2,
            presence_penalty=-2,
            seed=0,
            stop="x",
            metadata={"foo": "string"},
            user="user",
            safety_identifier="safety_identifier",
            store=True,
        )
        await completion_stream.response.aclose()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncAdaption) -> None:
        response = await async_client.chat.completions.with_raw_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
            stream=True,
        )

        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        stream = await response.parse()
        await stream.close()

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncAdaption) -> None:
        async with async_client.chat.completions.with_streaming_response.create(
            model="glm-5.2",
            messages=[
                {
                    "role": "system",
                    "content": "string",
                }
            ],
            stream=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            stream = await response.parse()
            await stream.close()

        assert cast(Any, response.is_closed) is True
