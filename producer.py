from confluent_kafka import Producer
import json
import random
import time
from datetime import datetime, timezone

producer = Producer({
    "bootstrap.servers": "localhost:9092"
})

TOPIC = "truck-telemetry"


def delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")
    else:
        print(
            f"Delivered to {msg.topic()} "
            f"[partition {msg.partition()}]"
        )


while True:
    truck_id = f"TRUCK-{random.randint(1, 50000):05d}"
    temperature = round(random.uniform(20, 45), 2)

    event = {
        "truck_id": truck_id,
        "temperature": temperature,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    producer.produce(
        TOPIC,
        value=json.dumps(event),
        callback=delivery_report
    )

    producer.poll(0)

    print(event)

    time.sleep(1)