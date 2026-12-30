from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TriageResult(BaseModel):
    """The validated issue category returned by the triage model."""

    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "Refund",
        "Return",
        "Damaged Product",
        "Order Status",
        "General",
    ] = Field(description="Customer support issue category")