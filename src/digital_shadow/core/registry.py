"""
Digital Shadow Engine
Component Registry

Provides a central registry for typed service location.
"""

from __future__ import annotations

from typing import Any
from typing import Dict
from typing import Type
from typing import TypeVar

from digital_shadow.core.exceptions import ComponentAlreadyRegisteredError
from digital_shadow.core.exceptions import ComponentNotRegisteredError


T = TypeVar("T")


class Registry:
    """
    Generic Service Locator / Dependency Registry.
    """

    def __init__(self) -> None:
        self._services: Dict[Type[Any], Any] = {}

    def register(self, interface: Type[T], implementation: T) -> None:
        """
        Register an implementation for a specific interface or type.
        """
        if interface in self._services:
            raise ComponentAlreadyRegisteredError(
                f"Service for {interface.__name__} is already registered."
            )
        self._services[interface] = implementation

    def get(self, interface: Type[T]) -> T:
        """
        Retrieve a registered service.
        """
        implementation = self._services.get(interface)
        if implementation is None:
            raise ComponentNotRegisteredError(
                f"No service registered for {interface.__name__}."
            )
        return implementation

    def override(self, interface: Type[T], implementation: T) -> None:
        """
        Override a registered service (useful for testing).
        """
        self._services[interface] = implementation

    def clear(self) -> None:
        """
        Clear all registered services.
        """
        self._services.clear()