"""Sewing Studio API process entrypoint.

This module is the SS-000 baseline. It serves a health check and does not
implement product behavior.
"""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Liveness payload. It does not report database or dependency health."""

    status: Literal["ok"]


app = FastAPI(
    title="Sewing Studio API",
    version="0.1.0",
    description=(
        "Engineering baseline. This service exposes a health check only. "
        "It does not implement accounts, measurements, catalogue, projects, "
        "exports, or pattern drafting."
    ),
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Report that the API process is running."""
    return HealthResponse(status="ok")
