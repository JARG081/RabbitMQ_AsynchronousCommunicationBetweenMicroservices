import json

import pika

# Shared RabbitMQ topology settings used by both publisher and consumer.
RABBITMQ_HOST = "localhost"
EXCHANGE_NAME = "payments.exchange"
EXCHANGE_TYPE = "direct"
QUEUE_NAME = "payments.queue"
ROUTING_KEY = "payments.created"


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

        # Fair dispatch: let one consumer process one message at a time.
        channel.basic_qos(prefetch_count=1)

        def on_message(ch, method, _properties, body: bytes) -> None:
            try:
                payload = json.loads(body.decode("utf-8"))
                print("[x] Received message:")
                print(json.dumps(payload, indent=2, ensure_ascii=False))
            except json.JSONDecodeError as exc:
                print(f"[!] Invalid JSON message: {exc}")
                print(f"[!] Raw body: {body!r}")
            except Exception as exc:
                print(f"[!] Consumer processing error: {exc}")
            finally:
                # Always acknowledge so the queue does not get stuck.
                ch.basic_ack(delivery_tag=method.delivery_tag)

        channel.basic_consume(queue=QUEUE_NAME, on_message_callback=on_message)

        print("[*] Waiting for messages. Press CTRL+C to stop.")
        channel.start_consuming()

    except KeyboardInterrupt:
        print("\n[i] Consumer stopped by user.")
    except Exception as exc:
        print(f"[!] Consumer error: {exc}")
    finally:
        if connection and connection.is_open:
            connection.close()
            print("[i] Consumer connection closed.")


if __name__ == "__main__":
    main()
