# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional

from .._models import BaseModel

__all__ = ["ResponseUsage"]


class ResponseUsage(BaseModel):
    input_tokens: int

    output_tokens: int

    total_tokens: int

    input_tokens_details: Optional[Dict[str, object]] = None

    output_tokens_details: Optional[Dict[str, object]] = None
