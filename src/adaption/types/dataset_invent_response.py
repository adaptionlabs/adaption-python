# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DatasetInventResponse"]


class DatasetInventResponse(BaseModel):
    estimate: bool
    """True when this response priced the request without running it."""

    id: Optional[str] = None
    """Dataset id, or null on an estimate.

    Pass it straight to `finetune_jobs.create` or `autoscientist.create` once the
    status is `succeeded`.
    """

    name: str
    """Display name, echoed from the request or the default applied for you."""

    training_type: Literal["instruction_dataset", "preference_pairs"]
    """Shape of the generated data, echoed from the request."""

    domains: List[str]
    """
    Domain codes the generation covers, echoed from the request — including any
    inferred from `subdomains`.
    """

    subdomains: List[str]
    """Subdomain codes the generation is narrowed to, if any."""

    rows: Optional[int] = None
    """Number of rows requested."""

    status: Optional[Literal["pending", "running", "awaiting_input", "succeeded", "failed"]] = None
    """Lifecycle status, or null on an estimate.

    A fresh generation is always `running`; poll `GET /datasets/{dataset_id}` until
    it reports `succeeded` or `failed`.
    """

    created_at: Optional[datetime] = None
    """When the dataset was created, or null on an estimate."""

    estimated_credits: float
    """Credits this generation consumes.

    Billed on the post-expansion row count, so a translated request quotes above its
    `rows`. Invent pricing is still provisional, so treat the figure as indicative.
    """

    available_credits: float
    """Credits currently available to your team."""
