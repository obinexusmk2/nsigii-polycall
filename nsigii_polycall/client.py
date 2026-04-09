"""
nsigii_polycall.client
======================
PolyCallClient — thin client for sending messages to the PolyCallBus.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
import logging

from nsigii_polycall.message import PolyCallMessage, PolyCallRoute
from nsigii_polycall.bus import PolyCallBus

logger = logging.getLogger("nsigii.polycall.client")


class PolyCallClient:
    """
    Thin client that wraps a PolyCallBus and provides a high-level
    call() interface for inter-SDK communication.

    Usage
    -----
    ::

        bus    = PolyCallBus()
        client = PolyCallClient(source="nsigii-never-toy", bus=bus)
        result = client.call(
            destination="nsigii-trident",
            method="run_cycle",
            payload={"intent": intent.to_dict()},
        )
    """

    def __init__(self, source: str, bus: PolyCallBus):
        self._source = source
        self._bus    = bus

    def call(
        self,
        destination : str,
        method      : str,
        payload     : Optional[Dict[str, Any]] = None,
        reply_to    : Optional[str] = None,
        metadata    : Optional[Dict[str, Any]] = None,
    ) -> List[Any]:
        """
        Send a PolyCallMessage and return the list of handler results.

        Parameters
        ----------
        destination : Target SDK / handler name.
        method      : Method to invoke.
        payload     : Data to pass to the handler.
        reply_to    : Optional return address.
        metadata    : Optional key-value annotations.
        """
        route   = PolyCallRoute(
            source=self._source,
            destination=destination,
            method=method,
        )
        message = PolyCallMessage(
            route    = route,
            payload  = payload or {},
            reply_to = reply_to,
            metadata = metadata or {},
        )
        logger.debug(
            f"[PolyCallClient:{self._source}] Calling "
            f"{destination!r}.{method!r} (msg={message.message_id!r})"
        )
        return self._bus.publish(message)

    def broadcast(
        self,
        destinations : List[str],
        method       : str,
        payload      : Optional[Dict[str, Any]] = None,
    ) -> Dict[str, List[Any]]:
        """Send the same message to multiple destinations."""
        return {
            dest: self.call(dest, method, payload)
            for dest in destinations
        }
