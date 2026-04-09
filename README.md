# nsigii-polycall

**NSIGII PolyCall**: inter-SDK publish/subscribe message bus.

Part of the **OBINexus NSIGII Python SDK Suite**.

## Overview

PolyCall is the inter-SDK communication fabric — a lightweight pub/sub message bus using newline-delimited JSON over TCP. Any NSIGII module can publish `PolyCallMessage` objects and subscribe to topics across process and language boundaries.

## Key Components

- **`PolyCallBus`** — in-process pub/sub bus with topic routing
- **`PolyCallDispatcher`** — multi-subscriber fan-out dispatcher
- **`PolyCallClient`** — TCP client for remote bus connections
- **`PolyCallMessage`** — dataclass: `topic`, `payload`, `source`, `timestamp`
- **`PolyCallRoute`** — named routing endpoint

## Protocol

Messages are newline-delimited JSON over TCP (default port `7420`):

```json
{"topic": "drift.green", "payload": {"dr": -1.2}, "source": "android-phone", "timestamp": 1712694000.0}
```

## Usage

```python
from nsigii_polycall.bus import PolyCallBus
from nsigii_polycall.message import PolyCallMessage

bus = PolyCallBus()
bus.subscribe("drift.*", lambda msg: print(f"Received: {msg.topic}"))
bus.publish(PolyCallMessage(topic="drift.green", payload={"dr": -1.2}, source="sensor"))
```

## License

OBINexus Sovereign License 1.0 — © Nnamdi Michael Okpala / OBINexus
