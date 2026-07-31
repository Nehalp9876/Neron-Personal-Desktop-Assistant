"""Event-driven communication bus for internal messaging."""

import asyncio
from collections import defaultdict
from typing import Any, Callable, Coroutine

from backend.logger import logger


EventHandler = Callable[..., Coroutine[Any, Any, None]]


class EventBus:
    """Publish-subscribe event bus for inter-module communication."""

    def __init__(self):
        self._subscribers: dict[str, list[EventHandler]] = defaultdict(list)

    def subscribe(self, event: str, handler: EventHandler):
        """Subscribe a handler to an event."""
        self._subscribers[event].append(handler)
        logger.debug(f"Subscribed handler to event: {event}")

    def unsubscribe(self, event: str, handler: EventHandler):
        """Unsubscribe a handler from an event."""
        if handler in self._subscribers[event]:
            self._subscribers[event].remove(handler)

    async def emit(self, event: str, data: dict[str, Any] | None = None):
        """Emit an event to all subscribers."""
        handlers = self._subscribers.get(event, [])
        logger.debug(f"Emitting event: {event} to {len(handlers)} handlers")
        results = await asyncio.gather(
            *(handler(event, data or {}) for handler in handlers),
            return_exceptions=True,
        )
        for result in results:
            if isinstance(result, Exception):
                logger.error(f"Event handler error: {result}")

