# RabbitMQ Python Example (Publisher + Consumer)

This project contains two separate console applications using Python 3 and `pika`:

- `publisher.py`: publishes JSON payment events
- `consumer.py`: consumes and prints JSON payment events

## Requirements

- Python 3
- RabbitMQ running locally

## Install Dependencies

```bash
pip install pika
```

## Run RabbitMQ Locally (Docker)

Use the RabbitMQ image with the management UI:

```bash
docker run -d --name rabbitmq \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3-management
```

Management UI: http://localhost:15672  
Default credentials: `guest` / `guest`

## Run the Applications

Open two terminals in this folder.

1. Start the consumer:

```bash
python consumer.py
```

2. Start the publisher:

```bash
python publisher.py
```

The publisher sends 5 persistent JSON messages to a durable queue through a direct exchange.
The consumer reads, deserializes, prints each message, and acknowledges (`basic_ack`) every message after processing.

## Example JSON Message

```json
{
  "eventType": "PaymentCreated",
  "paymentId": "PAY-001",
  "amount": 150000,
  "status": "APPROVED",
  "createdAt": "2026-04-23T10:00:00"
}
```
