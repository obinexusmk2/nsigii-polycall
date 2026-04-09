"""
nsigii-polycall
===============
PolyCall — inter-SDK communication layer for NSIGII.

PolyCall enables any NSIGII SDK to call any other SDK across
language or process boundaries through a unified dispatch protocol.
It is the "polico" (political fabric) described in NSIGII_NotA —
the transport layer that stitches the three pillars and supporting
SDKs into a coherent system.

Components
----------
- PolyCallMessage   : Typed message envelope
- PolyCallBus       : In-process publish/subscribe message bus
- PolyCallDispatcher: Routes messages to registered handlers
- PolyCallClient    : Thin client for sending messages to any handler
"""

from nsigii_polycall.message import PolyCallMessage, PolyCallRoute
from nsigii_polycall.bus import PolyCallBus
from nsigii_polycall.dispatcher import PolyCallDispatcher
from nsigii_polycall.client import PolyCallClient

__version__ = "0.1.0"
__all__ = [
    "PolyCallMessage",
    "PolyCallRoute",
    "PolyCallBus",
    "PolyCallDispatcher",
    "PolyCallClient",
]
