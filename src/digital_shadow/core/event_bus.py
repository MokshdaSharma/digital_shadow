"""
Asynchronous Publish / Subscribe Event Bus.
"""

from __future__ import annotations

import asyncio
from collections import defaultdict
from typing import Any, Awaitable, Callable

from configs.logging import logger

EventHandler = Callable[[Any], Awaitable[None]]


class EventBus:

    def __init__(self) -> None:
        self._subscribers: dict[str, list[EventHandler]] = defaultdict(list)

    def subscribe(
        self,
        event_name: str,
        handler: EventHandler,
    ) -> None:
        self._subscribers[event_name].append(handler)

        logger.debug(
            f"Subscribed {handler.__name__} -> {event_name}"
        )

    async def publish(
        self,
        event_name: str,
        payload: Any = None,
    ) -> None:

        handlers = self._subscribers.get(event_name)

        if not handlers:
            return

        await asyncio.gather(
            *(
                handler(payload)
                for handler in handlers
            )
        )

    def unsubscribe(
        self,
        event_name: str,
        handler: EventHandler,
    ) -> None:

        if event_name not in self._subscribers:
            return

        if handler in self._subscribers[event_name]:
            self._subscribers[event_name].remove(handler)

    def clear(self) -> None:
        self._subscribers.clear()