import json
import random
import time
from datetime import datetime, timezone
from confluent_kafka import Producer

KAFKA_BROKER = "localhost:9092"
TOPIC = "iot_container_telemetry"

CONTAINERS = [
    {"container_id": "CONT-A01", "commodity": "AVOCADO", "base_temp": 5.0, "base_hum": 88.0, "route_id": "RT-01", "qty_kg": 18000, "drift": True},
    {"container_id": "CONT-B02", "commodity": "BERRIES", "base_temp": 1.5, "base_hum": 92.0, "route_id": "RT-02", "qty_kg": 12000, "drift": False},
    {"container_id": "CONT-C03", "commodity": "MANGO",   "base_temp": 10.0, "base_hum": 85.0, "route_id": "RT-03", "qty_kg": 20000, "drift": False},
    {"container_id": "CONT-D04", "commodity": "BANANA",  "base_temp": 13.5, "base_hum": 90.0, "route_id": "RT-04", "qty_kg": 22000, "drift": False},
    {"container_id": "CONT-E05", "commodity": "AVOCADO", "base_temp": 5.2, "base_hum": 87.0, "route_id": "RT-05", "qty_kg": 17500, "drift": True},
]

def delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")

def run_producer(total_batches=60, delay_sec=1.0):
    producer = Producer({"bootstrap.servers": KAFKA_BROKER})
    print(f"Streaming telemetry to topic '{TOPIC}'...")

    for step in range(total_batches):
        for c in CONTAINERS:
            drift_offset = (step * 0.18) if c["drift"] else random.uniform(-0.3, 0.3)
            temp_c = round(c["base_temp"] + drift_offset + random.uniform(-0.2, 0.2), 2)
            humidity_pct = round(min(99.5, c["base_hum"] + (drift_offset * 0.8) + random.uniform(-1.0, 1.0)), 2)
            vibration_g = round(random.uniform(0.05, 0.45), 3)

            payload = {
                "event_id": f"{c['container_id']}-{int(time.time() * 1000)}-{step}",
                "event_timestamp": datetime.now(timezone.utc).isoformat(),
                "container_id": c["container_id"],
                "commodity": c["commodity"],
                "route_id": c["route_id"],
                "cargo_weight_kg": c["qty_kg"],
                "temperature_c": temp_c,
                "humidity_pct": humidity_pct,
                "vibration_g": vibration_g,
                "gps": {
                    "lat": round(17.6868 + (step * 0.01), 4),
                    "lon": round(83.2185 + (step * 0.01), 4),
                    "distance_covered_km": step * 12
                }
            }

            producer.produce(
                TOPIC,
                key=c["container_id"].encode("utf-8"),
                value=json.dumps(payload).encode("utf-8"),
                callback=delivery_report
            )

        producer.poll(0)
        print(f"[Batch {step + 1}/{total_batches}] Sent 5 container readings.")
        time.sleep(delay_sec)

    producer.flush()
    print("Streaming complete.")

if _name_ == "_main_":
    run_producer()
