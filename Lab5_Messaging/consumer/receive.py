import pika
import time

credentials = pika.PlainCredentials('user', 'password')
parameters = pika.ConnectionParameters(
    'my_rabbitmq', 5672, '/', credentials
)

def callback(ch, method, properties, body):
    print(f"[x] Received {body.decode()}")

    time.sleep(2)  # Giả lập xử lý chậm

    print("[x] Order Processed")

    # BÁO ĐÃ XỬ LÝ XONG
    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_consuming():
    time.sleep(40)

    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()

    channel.queue_declare(queue='order_queue', durable=True)

    # Fair dispatch
    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue='order_queue',
        on_message_callback=callback
    )

    print("[*] Waiting for orders...")
    channel.start_consuming()

if __name__ == "__main__":
    start_consuming()
