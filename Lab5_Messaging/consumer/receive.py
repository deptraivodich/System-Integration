import pika
import time

# --------------------------------------------------
# STEP 1: Hàm xử lý message nhận được từ queue
# --------------------------------------------------
def callback(ch, method, properties, body):
    print(f"Received {body.decode()}")
    time.sleep(2)
    print("Processed")
    ch.basic_ack(delivery_tag=method.delivery_tag)

# --------------------------------------------------
# STEP 2: Khai báo thông tin kết nối RabbitMQ
# --------------------------------------------------
parameters = pika.ConnectionParameters(
    host='my_rabbitmq',
    credentials=pika.PlainCredentials('user', 'password')
)

# --------------------------------------------------
# STEP 3: Chờ RabbitMQ sẵn sàng
# --------------------------------------------------
while True:
    try:
        connection = pika.BlockingConnection(parameters)
        break
    except pika.exceptions.AMQPConnectionError:
        print("Consumer: RabbitMQ not ready, retrying...")
        time.sleep(5)

# --------------------------------------------------
# STEP 4: Tạo channel và queue
# --------------------------------------------------
channel = connection.channel()
channel.queue_declare(queue='order_queue')

# --------------------------------------------------
# STEP 5: Cấu hình consumer
# --------------------------------------------------
channel.basic_qos(prefetch_count=1)
channel.basic_consume(
    queue='order_queue',
    on_message_callback=callback
)

# --------------------------------------------------
# STEP 6: Bắt đầu lắng nghe message
# --------------------------------------------------
print("Waiting for messages...")
channel.start_consuming()
