# StreamForge-
# M3 — Stream Processing

M3 is implemented as a Bytewax Kafka consumer topology in `bytewax/flow.py`.
It consumes `truck.telemetry.raw`, filters malformed and non-positive-temperature
events, maps valid events into a stable `truck_telemetry_processed` envelope,
and produces them to `truck.telemetry.bytewax.normalized`.

The filtering and mapping contract is isolated in `app/stream_processing.py` and
covered by `tests/test_m3_stream_processing.py`. This makes malformed records a
normal data-quality outcome rather than a consumer crash.

Run the M3 consumer (with the Kafka stack already available):

```powershell
docker compose -f docker-compose.yml -f docker-compose.stream.yml --profile bytewax up --build --scale bytewax=2
```

Useful configuration values are `RAW_TOPIC`, `BYTEWAX_OUTPUT_TOPIC`,
`BYTEWAX_CONSUMER_GROUP`, and `BYTEWAX_AUTO_OFFSET_RESET`. Multiple Bytewax
replicas share the consumer group, so Kafka assigns partitions across them.

M3 intentionally does not own state windows, RocksDB, recovery, metrics, or the
dashboard; those belong to M4–M6.
