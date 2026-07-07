"""
Digital Shadow Engine
Ingestion Pipeline

Routes raw data to the appropriate ingestor for processing.
"""

from __future__ import annotations

from typing import Any
from typing import Dict
from typing import List

from digital_shadow.configs.logging import logger
from digital_shadow.core.exceptions import DigitalShadowError
from digital_shadow.ingestion.base_ingestor import BaseIngestor
from digital_shadow.memory.models.memory_record import MemoryRecord
from digital_shadow.memory.short_term.short_term_memory import ShortTermMemory


class IngestionError(DigitalShadowError):
    pass


class IngestionPipeline:
    """
    Manages data extractors and routes incoming data to them.
    Processed data is then pushed to ShortTermMemory.
    """

    def __init__(self, memory_buffer: ShortTermMemory) -> None:
        self.memory_buffer = memory_buffer
        self._ingestors: Dict[str, BaseIngestor] = {}

    def register_ingestor(self, ingestor: BaseIngestor) -> None:
        """
        Register a new ingestor for specific data types.
        """
        for data_type in ingestor.supported_types:
            self._ingestors[data_type] = ingestor
            logger.debug(f"Registered Ingestor for type: {data_type}")

    async def ingest(self, data_type: str, raw_data: Any, metadata: Dict[str, Any] | None = None) -> List[MemoryRecord]:
        """
        Route data to the correct ingestor and store the result.
        """
        ingestor = self._ingestors.get(data_type)
        if not ingestor:
            raise IngestionError(f"No ingestor registered for data type: {data_type}")
            
        logger.info(f"Ingesting data of type: {data_type}")
        
        try:
            records = await ingestor.process(raw_data, metadata)
            
            # Immediately dump the extracted knowledge into short-term buffer
            for record in records:
                await self.memory_buffer.store(record)
                
            logger.info(f"Successfully ingested and buffered {len(records)} records.")
            return records
        except Exception as e:
            logger.error(f"Ingestion failed for type {data_type}: {e}")
            raise IngestionError(f"Failed to process {data_type}: {e}")
