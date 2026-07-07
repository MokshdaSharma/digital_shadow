"""
In-memory Cache Manager
"""

from __future__ import annotations

import time
from typing import Any


class Cache:

    def __init__(self) -> None:

        self._cache: dict[str, Any] = {}
        self._expiry: dict[str, float] = {}

    def set(
        self,
        key: str,
        value: Any,
        ttl: float | None = None,
    ) -> None:

        self._cache[key] = value

        if ttl is not None:
            self._expiry[key] = time.time() + ttl

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:

        if key in self._expiry:

            if time.time() > self._expiry[key]:

                self.delete(key)

                return default

        return self._cache.get(key, default)

    def exists(self, key: str) -> bool:

        return self.get(key) is not None

    def delete(self, key: str) -> None:

        self._cache.pop(key, None)
        self._expiry.pop(key, None)

    def clear(self) -> None:

        self._cache.clear()
        self._expiry.clear()

    def size(self) -> int:

        return len(self._cache)