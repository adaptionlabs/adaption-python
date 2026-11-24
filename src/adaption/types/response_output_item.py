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
    `file_search_call` or `web_search_call`. Fields beyond the ones listed depend on
    the type.
    """

    id: Optional[str] = None
    """Identifier of the output item."""

    status: Optional[str] = None
    """Status of the item, such as `completed` or `in_progress`."""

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
