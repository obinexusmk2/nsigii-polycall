"""
nsigii_polycall.bus
===================
PolyCallBus — in-process publish/subscribe message bus.
"""

from __future__ import annotations
from typing import Callable, Dict, List, Optional, Any
import logging

from nsigii_polycall.message import PolyCallMessage

logger = logging.getLogger("nsigii.polycall.bus")

Handler = Callable[[PolyCallMessage], Optional[Any]]


class PolyCallBus:
    """
    A lightweight synchronous publish/subscribe bus for NSIGII inter-SDK calls.

    SDKs subscribe to topics (destination names). When a message is published,
    all handlers subscribed to that destination are invoked in order.

    Usage
    -----
    ::

        bus = PolyCallBus()
        bus.subscribe("nsigii-trident", my_trident_handler)
        bus.publish(message)
    """

    def __init__(self):
        self._subscriptions: Dict[str, List[Handler]] = {}
        self._message_log: List[PolyCallMessage] = []

    def subscribe(self, destination: str, handler: Handler) -> None:
        if destination not in self._subscriptions:
            self._subscriptions[destination] = []
        self._subscriptions[destination].append(handler)
        logger.info(
            f"[PolyCallBus] Subscribed handler {handler.__name__!r} "
            f"→ destination={destination!r}"
        )

    def unsubscribe(self, destination: str, handler: Handler) -> None:
        if destination in self._subscriptions:
            self._subscriptions[destination] = [
                h for h in self._subscriptions[destination] if h is not handler
            ]

    def publish(self, message: PolyCallMessage) -> List[Any]:
        """
        Publish a message to its destination.
        Returns a list of handler results.
        """
        self._message_log.append(message)
        dest     = message.route.destination
        handlers = self._subscriptions.get(dest, [])

        if not handlers:
            logger.warning(
                f"[PolyCallBus] No handlers for destination={dest!r} "
                f"(msg={message.message_id!r})"
            )
            return []

        results = []
        for handler in handlers:
            try:
                result = handler(message)
                results.append(result)
                logger.debug(
                    f"[PolyCallBus] Handler {handler.__name__!r} "
                    f"→ {result!r}"
                )
            except Exception as exc:
                logger.error(
                    f"[PolyCallBus] Handler {handler.__name__!r} "
                    f"raised {exc!r}"
                )
                results.append(None)

        return results

    @property
    def message_log(self) -> List[PolyCallMessage]:
        return list(self._message_log)

    @property
    def subscriptions(self) -> Dict[str, int]:
        return {dest: len(handlers) for dest, handlers in self._subscriptions.items()}
