"""Stateless telemetry transformations used by the M3 Bytewax consumer flow."""

from __future__ import annotations

from datetime import datetime, timezone
import math
from typing import Any

import orjson


def decode_filter_map(value: bytes | str | None) -> dict[str, Any] | None:
    """Decode one Kafka value, reject invalid telemetry, and normalize its shape.

    ``None`` is deliberately returned for malformed or invalid data so the
    Bytewax flow can filter it without failing the consumer process.
    """
    try:
        event = orjson.loads(value)
    except (TypeError, orjson.JSONDecodeError):
        return None

    if not isinstance(event, dict):
        return None
    identity_fields = ("event_id", "truck_id", "event_ts")
    if any(
        not isinstance(event.get(field), str) or not event[field].strip()
        for field in identity_fields
    ):
        return None

    temperature = event.get("temperature")
    if isinstance(temperature, bool):
        return None
    try:
        temperature = float(temperature)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(temperature) or temperature <= 0:
        return None

    # Keep event time as supplied: windowing/state are owned by M4, not M3.
    return {
        "type": "truck_telemetry_processed",
        "event_id": event["event_id"].strip(),
        "truck_id": event["truck_id"].strip(),
        "temperature": temperature,
        "event_ts": event["event_ts"].strip(),
        "processor": "bytewax",
        "processed_at": datetime.now(timezone.utc).isoformat(),
    }
