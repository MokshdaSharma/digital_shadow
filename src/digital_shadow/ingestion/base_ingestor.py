"""
Digital Shadow Engine
Base Ingestor

Defines the core interface for data parsers and extractors.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod
from typing import Any
from typing import Dict
from typing import List

from digital_shadow.memory.models.memory_record import MemoryRecord


class BaseIngestor(ABC):
    """
    Abstract interface for parsing raw data into structured memory records.
    """

    @property
    @abstractmethod
    def supported_types(self) -> List[str]:
        """
        Returns a list of MIME types or data identifiers this ingestor supports.
        """
        pass

    @abstractmethod
    async def process(self, raw_data: Any, metadata: Dict[str, Any] | None = None) -> List[MemoryRecord]:
        """
        Process the raw data and extract structured information.
        Returns a list of MemoryRecords ready for storage.
        """
        pass
