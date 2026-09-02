import orjson

from app.stream_processing import decode_filter_map


def test_m3_filters_invalid_events_and_normalizes_valid_events():
    payload = {
        "event_id": "event-1",
        "truck_id": "TRUCK-00001",
        "temperature": "21.5",
        "event_ts": "2026-08-28T10:00:00+00:00",
        "untrusted_extra": "not forwarded",
    }

    processed = decode_filter_map(orjson.dumps(payload))

    assert processed is not None
    assert processed["type"] == "truck_telemetry_processed"
    assert processed["event_id"] == "event-1"
    assert processed["truck_id"] == "TRUCK-00001"
    assert processed["temperature"] == 21.5
    assert processed["event_ts"] == payload["event_ts"]
    assert processed["processor"] == "bytewax"
    assert "processed_at" in processed
    assert "untrusted_extra" not in processed


def test_m3_filters_malformed_and_non_positive_temperature_events():
    assert decode_filter_map(b"not-json") is None
    assert decode_filter_map(orjson.dumps({"event_id": "e", "truck_id": "t", "temperature": 0, "event_ts": "now"})) is None
    assert decode_filter_map(orjson.dumps({"event_id": "e", "truck_id": "t", "temperature": True, "event_ts": "now"})) is None
