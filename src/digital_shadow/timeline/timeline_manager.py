"""
Digital Shadow Engine
Timeline Manager

Anchors episodic memories chronologically.
"""

from __future__ import annotations

import bisect
from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.memory.models.memory_record import MemoryRecord


class TimelineManager:
    """
    Maintains an ordered chronological index of events (episodic memories).
    """

    def __init__(self) -> None:
        # For this phase, we maintain an in-memory chronological list of records.
        # In a fully production system, this would query a time-series DB (like TimescaleDB).
        self._timeline: List[MemoryRecord] = []

    async def add_event(self, record: MemoryRecord) -> None:
        """
        Add an event to the timeline, maintaining chronological order.
        """
        if not record.timestamp:
            logger.warning(f"Record {record.id} missing timestamp. Cannot add to timeline.")
            return

        # Insert maintaining sort order based on timestamp
        keys = [r.timestamp for r in self._timeline if r.timestamp]
        idx = bisect.bisect_right(keys, record.timestamp)
        self._timeline.insert(idx, record)
        
        logger.debug(f"Added event to timeline: {record.id} at {record.timestamp}")

    async def get_events_in_range(self, start_iso: str, end_iso: str) -> List[MemoryRecord]:
        """
        Retrieve all events that occurred between start_iso and end_iso.
        """
        # Linear search for now, could be binary search optimized
        results = []
        for record in self._timeline:
            if not record.timestamp:
                continue
            if start_iso <= record.timestamp <= end_iso:
                results.append(record)
        return results

    async def get_recent_events(self, limit: int = 50) -> List[MemoryRecord]:
        """
        Get the most recent events on the timeline.
        """
        return self._timeline[-limit:]
