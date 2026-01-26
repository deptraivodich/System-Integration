import pika
import time

# --------------------------------------------------
# STEP 1: Khai báo thông tin kết nối tới RabbitMQ
# - host: tên service RabbitMQ trong docker-compose
# - credentials: user và password đã khai báo
# --------------------------------------------------
parameters = pika.ConnectionParameters(
    host='my_rabbitmq',
    credentials=pika.PlainCredentials('user', 'password')
)

# --------------------------------------------------
# STEP 2: Chờ RabbitMQ sẵn sàng
# Do RabbitMQ khởi động chậm, producer sẽ thử kết nối
# liên tục cho tới khi kết nối thành công
# --------------------------------------------------
while True:
    try:
        connection = pika.BlockingConnection(parameters)
        break
    except pika.exceptions.AMQPConnectionError:
        print("Producer: RabbitMQ not ready, retrying...")
        time.sleep(5)

# --------------------------------------------------
# STEP 3: Tạo channel và queue
# Nếu queue chưa tồn tại thì RabbitMQ sẽ tự tạo
# --------------------------------------------------
channel = connection.channel()
channel.queue_declare(queue='order_queue')

# --------------------------------------------------
# STEP 4: Gửi message vào queue
# Mỗi giây gửi 1 đơn hàng
# --------------------------------------------------
for i in range(1, 6):
    message = f"Order #{i}"
    channel.basic_publish(
        exchange='',
        routing_key='order_queue',
        body=message
    )
    print(f"Sent {message}")
    time.sleep(1)

# --------------------------------------------------
# STEP 5: Đóng kết nối sau khi gửi xong
# --------------------------------------------------
connection.close()
