# Requirements

## Requisitos de sistema
- Python 3 (recomendado 3.10+)
- Docker (opcional, para levantar RabbitMQ local)
- RabbitMQ accesible en `localhost:5672`

## Dependencias Python
Instalacion minima:

```bash
pip install pika
```

## Dependencias del proyecto
- `pika==1.3.2` (cliente AMQP para Python)

## Puertos utilizados
- `5672`: protocolo AMQP
- `15672`: interfaz web de RabbitMQ Management

## Comprobaciones rapidas
Ver version de Python:

```bash
python --version
```

Verificar instalacion de pika:

```bash
python -m pip show pika
```

Verificar sintaxis de apps:

```bash
python -m py_compile publisher.py consumer.py
```
