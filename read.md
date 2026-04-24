# Read

## Resumen
Este proyecto tiene dos aplicaciones de consola en Python que usan RabbitMQ:

- `publisher.py`: publica mensajes JSON en un exchange `direct`.
- `consumer.py`: consume mensajes JSON desde una cola y hace `ack`.

## Flujo
1. El publisher se conecta a RabbitMQ en `localhost`.
2. Declara exchange y cola durables.
3. Publica 5 mensajes persistentes en formato JSON.
4. El consumer recibe, deserializa, imprime y confirma cada mensaje.

## Archivos principales
- `publisher.py`
- `consumer.py`
- `README.md`
- `deploy.md`
- `requirements.md`

## Ejecucion rapida
En dos terminales:

```bash
python consumer.py
```

```bash
python publisher.py
```
