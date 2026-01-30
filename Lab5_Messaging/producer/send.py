import pika
import time
import json
import random

credentials = pika.PlainCredentials('user', 'password')
parameters = pika.ConnectionParameters(
    'my_rabbitmq', 5672, '/', credentials
)

def send_orders():
    time.sleep(40)  # Chờ RabbitMQ sẵn sàng

    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()

    # Tạo queue
    channel.queue_declare(queue='order_queue', durable=True)

    for i in range(1, 11):
        order = {
            "id": i,
            "customer": f"User_{i}",
            "amount": random.randint(100, 500)
        }

        message = json.dumps(order)

        channel.basic_publish(
            exchange='',
            routing_key='order_queue',
            body=message,
            properties=pika.BasicProperties(
                delivery_mode=2
            )   
        )


        print(f"[x] Sent Order #{i}")
        time.sleep(1)

    connection.close()

if __name__ == "__main__":
    send_orders()
