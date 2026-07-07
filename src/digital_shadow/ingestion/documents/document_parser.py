"""
Digital Shadow Engine
Document Parser

Parses raw text documents into memory chunks.
"""

from __future__ import annotations

import datetime
from typing import Any
from typing import Dict
from typing import List

from digital_shadow.ingestion.base_ingestor import BaseIngestor
from digital_shadow.memory.models.memory_record import MemoryRecord


class DocumentParser(BaseIngestor):
    """
    Basic parser that converts plain text documents into chunked memory records.
    """

    @property
    def supported_types(self) -> List[str]:
        return ["text/plain", "document"]

    async def process(self, raw_data: Any, metadata: Dict[str, Any] | None = None) -> List[MemoryRecord]:
        if not isinstance(raw_data, str):
            raise ValueError("DocumentParser expects raw_data to be a string.")
            
        metadata = metadata or {}
        source = metadata.get("source", "document")
        
        # Simple splitting by paragraph for basic chunking
        chunks = [chunk.strip() for chunk in raw_data.split("\n\n") if chunk.strip()]
        
        records = []
        for idx, chunk in enumerate(chunks):
            chunk_meta = metadata.copy()
            chunk_meta["chunk_index"] = idx
            
            record = MemoryRecord(
                content=chunk,
                source=source,
                memory_type="episodic",  # Documents are ingested as events in time initially
                metadata=chunk_meta,
                timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
            )
            records.append(record)
            
        return records
