"""
nsigii_polycall.message
=======================
PolyCallMessage — typed envelope for inter-SDK communication.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, Optional
import uuid
import time


@dataclass
class PolyCallRoute:
    """Identifies the source and destination of a PolyCall message."""
    source      : str   # SDK name or component identifier
    destination : str   # Target SDK / handler name
    method      : str   # Method / action to invoke

    def __repr__(self) -> str:
        return f"{self.source} → {self.destination}.{self.method}()"


@dataclass
class PolyCallMessage:
    """
    Typed message envelope used by the PolyCall inter-SDK bus.

    Attributes
    ----------
    route       : Source, destination, and method identifiers.
    payload     : Arbitrary data to pass to the handler.
    message_id  : Auto-generated unique ID for tracing.
    timestamp   : Creation time (Unix).
    reply_to    : Optional return address for response routing.
    metadata    : Optional key-value annotations.
    """
    route       : PolyCallRoute
    payload     : Dict[str, Any]   = field(default_factory=dict)
    message_id  : str              = field(default_factory=lambda: str(uuid.uuid4())[:12])
    timestamp   : float            = field(default_factory=time.time)
    reply_to    : Optional[str]    = None
    metadata    : Dict[str, Any]   = field(default_factory=dict)

    def with_meta(self, key: str, value: Any) -> "PolyCallMessage":
        self.metadata[key] = value
        return self

    def to_dict(self) -> Dict[str, Any]:
        return {
            "message_id" : self.message_id,
            "route"      : repr(self.route),
            "payload"    : self.payload,
            "timestamp"  : self.timestamp,
            "reply_to"   : self.reply_to,
            "metadata"   : self.metadata,
        }

    def __repr__(self) -> str:
        return (
            f"<PolyCallMessage id={self.message_id!r} "
            f"route={self.route!r}>"
        )
