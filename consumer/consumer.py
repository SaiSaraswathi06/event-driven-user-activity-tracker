import pika
import json
import psycopg2
import os
import time

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
QUEUE_NAME = "user_events"

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "eventsdb")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")


def connect_db():
    while True:
        try:
            return psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD,
            )
        except:
            print("Waiting for DB...")
            time.sleep(3)


def save_event(event):
    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO user_activity (user_id, event_type, timestamp, metadata)
        VALUES (%s, %s, %s, %s)
        """,
        (
            event["user_id"],
            event["event_type"],
            event["timestamp"],
            json.dumps(event["metadata"]),
        ),
    )

    conn.commit()
    cur.close()
    conn.close()


def callback(ch, method, properties, body):
    event = json.loads(body)
    print("Received:", event)
    save_event(event)
    ch.basic_ack(delivery_tag=method.delivery_tag)


def main():
    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            channel = connection.channel()
            channel.queue_declare(queue=QUEUE_NAME, durable=True)

            channel.basic_qos(prefetch_count=1)
            channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)

            print("Waiting for messages...")
            channel.start_consuming()
        except:
            print("Retrying RabbitMQ...")
            time.sleep(5)


main()