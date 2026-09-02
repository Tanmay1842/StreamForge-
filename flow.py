"""Bytewax native high-throughput filtering and normalization topology.

This is the performance processing mode. The transactional Python worker remains
the correctness-first stateful/recovery mode; deploy this flow when lower
per-record overhead is required.
"""

import os

import orjson
from bytewax import operators as op
from bytewax.connectors.kafka import KafkaSink, KafkaSinkMessage, KafkaSource
from bytewax.dataflow import Dataflow

from app.stream_processing import decode_filter_map


BROKERS = os.getenv("BYTEWAX_BOOTSTRAP_SERVERS", "kafka:29092").split(",")
RAW_TOPIC = os.getenv("RAW_TOPIC", "truck.telemetry.raw")
OUTPUT_TOPIC = os.getenv("BYTEWAX_OUTPUT_TOPIC", "truck.telemetry.bytewax.normalized")
CONSUMER_GROUP = os.getenv("BYTEWAX_CONSUMER_GROUP", "streamforge-bytewax")
AUTO_OFFSET_RESET = os.getenv("BYTEWAX_AUTO_OFFSET_RESET", "earliest")


def decode_filter_and_map(message):
    """Make a valid, normalized record for the downstream Kafka topic."""
    event = decode_filter_map(message.value)
    if event is None:
        return None

    key = message.key or event["truck_id"].encode("utf-8")
    return KafkaSinkMessage(key, orjson.dumps(event))


flow = Dataflow("streamforge-bytewax")
raw = op.input(
    "telemetry_input",
    flow,
    KafkaSource(
        BROKERS,
        [RAW_TOPIC],
        add_config={"group.id": CONSUMER_GROUP, "auto.offset.reset": AUTO_OFFSET_RESET},
        batch_size=10_000,
    ),
)
mapped = op.map("decode_filter_map", raw, decode_filter_and_map)
valid_only = op.filter("valid_telemetry", mapped, lambda item: item is not None)
op.output("processed_output", valid_only, KafkaSink(BROKERS, OUTPUT_TOPIC))
