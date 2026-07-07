"""
Digital Shadow Engine
GitHub Parser

Parses GitHub events (commits, issues) into memory records.
"""

from __future__ import annotations

import datetime
from typing import Any
from typing import Dict
from typing import List

from digital_shadow.ingestion.base_ingestor import BaseIngestor
from digital_shadow.memory.models.memory_record import MemoryRecord


class GithubParser(BaseIngestor):
    """
    Parser for GitHub webhook payloads or API responses.
    """

    @property
    def supported_types(self) -> List[str]:
        return ["github/commit", "github/issue"]

    async def process(self, raw_data: Any, metadata: Dict[str, Any] | None = None) -> List[MemoryRecord]:
        if not isinstance(raw_data, dict):
            raise ValueError("GithubParser expects raw_data to be a JSON dictionary.")
            
        metadata = metadata or {}
        records = []
        
        # Determine event type
        event_type = metadata.get("event_type", "github/commit")
        
        if event_type == "github/commit":
            message = raw_data.get("message", "No message")
            author = raw_data.get("author", {}).get("name", "Unknown")
            url = raw_data.get("url", "")
            
            content = f"GitHub Commit by {author}: {message}"
            
            meta = metadata.copy()
            meta["url"] = url
            meta["author"] = author
            
            records.append(MemoryRecord(
                content=content,
                source="github",
                memory_type="episodic",
                metadata=meta,
                timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
            ))
            
        elif event_type == "github/issue":
            title = raw_data.get("title", "No title")
            body = raw_data.get("body", "")
            
            content = f"GitHub Issue: {title}\n{body}"
            records.append(MemoryRecord(
                content=content,
                source="github",
                memory_type="episodic",
                metadata=metadata,
                timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
            ))
            
        return records
