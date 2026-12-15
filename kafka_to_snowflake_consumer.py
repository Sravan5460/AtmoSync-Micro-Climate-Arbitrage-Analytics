import os
from dotenv import load_dotenv
from confluent_kafka import Consumer
import snowflake.connector

load_dotenv()

KAFKA_BROKER = "localhost:9092"
TOPIC = "iot_container_telemetry"
BATCH_SIZE = 25

def get_snowflake_conn():
    return snowflake.connector.connect(
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA"),
    )

def flush_buffer(cursor, rows):
    sql = """
        INSERT INTO ATMOSYNC_DB.RAW.RAW_IOT_TELEMETRY (KAFKA_PARTITION, KAFKA_OFFSET, RAW_PAYLOAD)
        SELECT %s, %s, PARSE_JSON(%s)
    """
    cursor.executemany(sql, rows)
    print(f"Inserted {len(rows)} IoT events into Snowflake RAW_IOT_TELEMETRY.")

def run_consumer():
    consumer = Consumer({
        "bootstrap.servers": KAFKA_BROKER,
        "group.id": "atmosync-snowflake-sink",
        "auto.offset.reset": "earliest"
    })
    consumer.subscribe([TOPIC])

    conn = get_snowflake_conn()
    cursor = conn.cursor()
    buffer = []

    print("Listening to Kafka and streaming into Snowflake...")
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                if buffer:
                    flush_buffer(cursor, buffer)
                    buffer.clear()
                continue
            if msg.error():
                print(f"Consumer error: {msg.error()}")
                continue

            buffer.append((
                msg.partition(),
                msg.offset(),
                msg.value().decode("utf-8")
            ))

            if len(buffer) >= BATCH_SIZE:
                flush_buffer(cursor, buffer)
                buffer.clear()
    except KeyboardInterrupt:
        if buffer:
            flush_buffer(cursor, buffer)
    finally:
        consumer.close()
        cursor.close()
        conn.close()

if _name_ == "_main_":
    run_consumer()
