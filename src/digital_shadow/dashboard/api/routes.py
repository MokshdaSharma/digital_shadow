"""
Digital Shadow Engine
Dashboard API Routes

Provides endpoints for a frontend dashboard to visualize the engine's state.
"""

from __future__ import annotations

from typing import Any
from typing import Dict

from fastapi import APIRouter
from fastapi import Depends

from digital_shadow.security.authentication import verify_api_key


router = APIRouter(
    prefix="/dashboard",
    tags=["dashboard"],
    dependencies=[Depends(verify_api_key)]
)

@router.get("/metrics")
async def get_metrics() -> Dict[str, Any]:
    """
    Retrieve core engine metrics (memory count, active agents, ingest rates).
    (Stubbed for phase 3).
    """
    # In a full implementation, this queries the StateStore and Memory systems
    return {
        "status": "healthy",
        "active_agents": 4,
        "memories_indexed": 1250,
        "recent_ingest_rate_per_min": 12.5,
        "current_emotion": "neutral"
    }

@router.get("/timeline")
async def get_timeline_summary() -> list[Dict[str, str]]:
    """
    Retrieve recent timeline events for visualization.
    """
    return [
        {"timestamp": "2026-07-07T10:00:00Z", "event": "Ingested GitHub commit."},
        {"timestamp": "2026-07-07T10:15:00Z", "event": "Simulated interaction with User A."}
    ]
