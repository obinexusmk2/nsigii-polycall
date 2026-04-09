"""
nsigii_polycall.dispatcher
==========================
PolyCallDispatcher — routes messages to registered method handlers.
"""

from __future__ import annotations
from typing import Callable, Dict, Any, Optional
import logging

from nsigii_polycall.message import PolyCallMessage

logger = logging.getLogger("nsigii.polycall.dispatcher")

MethodHandler = Callable[[PolyCallMessage], Any]


class PolyCallDispatcher:
    """
    Routes PolyCallMessages to registered method handlers.

    Handlers are registered as (destination, method) pairs.
    The dispatcher matches on both fields for precise routing.

    Usage
    -----
    ::

        dispatcher = PolyCallDispatcher()

        @dispatcher.on("nsigii-trident", "run_cycle")
        def handle_run_cycle(msg):
            ...

        result = dispatcher.dispatch(message)
    """

    def __init__(self):
        self._handlers: Dict[tuple[str, str], MethodHandler] = {}

    def on(self, destination: str, method: str):
        """Decorator to register a handler for (destination, method)."""
        def decorator(fn: MethodHandler) -> MethodHandler:
            self._handlers[(destination, method)] = fn
            logger.info(
                f"[PolyCallDispatcher] Registered: "
                f"{destination!r}.{method!r} → {fn.__name__!r}"
            )
            return fn
        return decorator

    def register(
        self, destination: str, method: str, handler: MethodHandler
    ) -> None:
        """Programmatic alternative to the @on decorator."""
        self._handlers[(destination, method)] = handler
        logger.info(
            f"[PolyCallDispatcher] Registered: "
            f"{destination!r}.{method!r} → {handler.__name__!r}"
        )

    def dispatch(self, message: PolyCallMessage) -> Optional[Any]:
        """
        Route a message to its handler.

        Returns the handler's return value, or None if no handler found.
        """
        key = (message.route.destination, message.route.method)
        handler = self._handlers.get(key)

        if handler is None:
            logger.warning(
                f"[PolyCallDispatcher] No handler for "
                f"{message.route.destination!r}.{message.route.method!r} "
                f"(msg={message.message_id!r})"
            )
            return None

        logger.debug(
            f"[PolyCallDispatcher] Dispatching msg={message.message_id!r} "
            f"→ {handler.__name__!r}"
        )
        return handler(message)

    @property
    def routes(self) -> list[str]:
        return [f"{d}.{m}()" for d, m in self._handlers]
