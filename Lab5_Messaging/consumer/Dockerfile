FROM python:3.10-slim

WORKDIR /app

COPY receive.py .

RUN pip install pika

CMD ["python", "receive.py"]
