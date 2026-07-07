"""
Digital Shadow Engine
State Management

Centralized state store for managing global engine state.
"""

from __future__ import annotations

from typing import Any
from typing import Dict
from typing import Optional


class StateStore:
    """
    Manages global state and context for the Digital Shadow Engine.
    """

    def __init__(self) -> None:
        self._state: Dict[str, Any] = {}

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieve a value from the state store."""
        return self._state.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set a value in the state store."""
        self._state[key] = value

    def delete(self, key: str) -> None:
        """Remove a value from the state store."""
        self._state.pop(key, None)

    def has(self, key: str) -> bool:
        """Check if a key exists in the state store."""
        return key in self._state

    def clear(self) -> None:
        """Clear all state."""
        self._state.clear()