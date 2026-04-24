# Deploy

## Objetivo
Levantar RabbitMQ localmente y ejecutar publisher/consumer para pruebas.

## 1) Levantar RabbitMQ con Docker
```bash
docker run -d --name rabbitmq-lab \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3-management
```

Verificar contenedor:

```bash
docker ps --filter "name=rabbitmq-lab"
```

Panel web:
- URL: http://localhost:15672
- Usuario: `guest`
- Password: `guest`

## 2) Instalar dependencias
```bash
pip install pika
```

## 3) Ejecutar aplicaciones
Terminal 1:

```bash
python consumer.py
```

Terminal 2:

```bash
python publisher.py
```

## 4) Validacion
- Publisher debe mostrar 5 mensajes enviados.
- Consumer debe mostrar 5 mensajes recibidos.
- No deben aparecer errores de conexion.

## 5) Parar RabbitMQ (opcional)
```bash
docker stop rabbitmq-lab
```

```bash
docker rm rabbitmq-lab
```
