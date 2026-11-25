# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .response_output_content import ResponseOutputContent

__all__ = ["ResponseOutputItem"]


class ResponseOutputItem(BaseModel):
    type: str
    """
    Item type, such as `message`, `reasoning`, `function_call`, `mcp_call`,
    `file_search_call`, `web_search_call` or `code_execution_call`. Fields beyond
    the ones listed depend on the type.
    """

    id: Optional[str] = None
    """Identifier of the output item."""

    status: Optional[str] = None
    """Status of the item, such as `completed` or `in_progress`.

    A `code_execution_call` is `completed`, `failed` or `timed_out`.
    """

    role: Optional[Literal["assistant"]] = None
    """Author of a `message` item."""

    content: Optional[List[ResponseOutputContent]] = None
    """Content parts of a `message` item."""

    name: Optional[str] = None
    """
    Name of the tool called, on `function_call`, `mcp_call` and
    `mcp_approval_request` items.
    """

    arguments: Optional[str] = None
    """
    JSON-encoded arguments for the tool, on `function_call`, `mcp_call` and
    `mcp_approval_request` items.
    """

    call_id: Optional[str] = None
    """
    Identifier to answer a `function_call` with: send it back as the `call_id` of a
    `function_call_output` input item.
    """

    server_label: Optional[str] = None
    """
    Label of the MCP server, on `mcp_call`, `mcp_approval_request` and
    `mcp_list_tools` items.
    """

    approval_request_id: Optional[str] = None
    """The approval request this `mcp_call` answers, if it needed approval."""

    output: Optional[str] = None
    """What the tool returned, on an `mcp_call` item."""

    error: Optional[str] = None
    """Why the tool call failed, on `mcp_call` and `mcp_list_tools` items."""

    tools: Optional[List[Dict[str, object]]] = None
    """Tools the server offers, on an `mcp_list_tools` item."""

    summary: Optional[List[Dict[str, object]]] = None
    """Summary parts of a `reasoning` item, each with `type` and `text`."""

    encrypted_content: Optional[str] = None
    """Opaque reasoning state to replay in a later request, on a `reasoning` item."""

    queries: Optional[List[str]] = None
    """Search queries, on a `file_search_call` item."""

    action: Optional[Dict[str, object]] = None
    """
    The search on a `web_search_call` item: `type`, `query`, `queries` and `sources`
    (the result URLs).
    """

    results: Optional[List[Dict[str, object]]] = None
    """
    Matched chunks on a `file_search_call` item, or search results on a
    `web_search_call` item (`citation_id`, `title`, `url`, and when available
    `summary`, `highlights`, `published_date`, `author`). Send the item back
    unchanged to replay it without a new search.
    """

    session_id: Optional[str] = None
    """Sandbox session of a `code_execution_call` item.

    Send it as the `session_id` of a `code_execution` tool to keep its files.
    """

    execution_id: Optional[str] = None
    """Identifier of the run, on a `code_execution_call` item."""

    language: Optional[Literal["python", "javascript", "typescript", "bash"]] = None
    """Language of the code, on a `code_execution_call` item."""

    code: Optional[str] = None
    """Code the model ran, on a `code_execution_call` item."""

    exit_code: Optional[int] = None
    """Exit code of the program, on a `code_execution_call` item.

    Null when the program did not run.
    """

    stdout: Optional[str] = None
    """Standard output, on a `code_execution_call` item."""

    stderr: Optional[str] = None
    """Standard error, on a `code_execution_call` item, or why the run failed."""

    stdout_truncated: Optional[bool] = None
    """Whether `stdout` was cut to the output limit."""

    stderr_truncated: Optional[bool] = None
    """Whether `stderr` was cut to the output limit."""

    sandbox_reused: Optional[bool] = None
    """Whether the run reused a sandbox from an earlier run in the session."""

    timing: Optional[Dict[str, object]] = None
    """
    Run timing in milliseconds, on a `code_execution_call` item: `sandbox_ms`,
    `execution_ms` and `total_ms`.
    """
