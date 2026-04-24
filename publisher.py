import json
import time
import uuid
from datetime import datetime, timezone

import pika

# Shared RabbitMQ topology settings used by both publisher and consumer.
RABBITMQ_HOST = "localhost"
EXCHANGE_NAME = "payments.exchange"
EXCHANGE_TYPE = "direct"
QUEUE_NAME = "payments.queue"
ROUTING_KEY = "payments.created"


def build_messages(total: int = 5) -> list[dict]:
    """Build a list of JSON-serializable payment events."""
    statuses = ["APPROVED", "PENDING", "REJECTED", "APPROVED", "APPROVED"]
    messages = []

    for i in range(total):
        message = {
            "eventType": "PaymentCreated",
            "paymentId": f"PAY-{uuid.uuid4().hex[:8].upper()}",
            "amount": 150000 + (i * 1000),
            "status": statuses[i % len(statuses)],
            "createdAt": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        }
        messages.append(message)

    return messages


def main() -> None:
    connection = None

    try:
        parameters = pika.ConnectionParameters(host=RABBITMQ_HOST)
        connection = pika.BlockingConnection(parameters)
        channel = connection.channel()

        # Declare exchange and queue as durable, then bind with routing key.
        channel.exchange_declare(
            exchange=EXCHANGE_NAME,
            exchange_type=EXCHANGE_TYPE,
            durable=True,
        )
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        channel.queue_bind(
            exchange=EXCHANGE_NAME,
            queue=QUEUE_NAME,
            routing_key=ROUTING_KEY,
        )

        for idx, payload in enumerate(build_messages(5), start=1):
            body = json.dumps(payload)

            # delivery_mode=2 makes the message persistent.
            channel.basic_publish(
                exchange=EXCHANGE_NAME,
                routing_key=ROUTING_KEY,
                body=body,
                properties=pika.BasicProperties(delivery_mode=2),
            )
            print(f"[x] Sent message {idx}: {body}")
            time.sleep(0.5)

    except Exception as exc:
        print(f"[!] Publisher error: {exc}")
    finally:
        if connection and connection.is_open:
            connection.close()
            print("[i] Publisher connection closed.")


if __name__ == "__main__":
    main()
