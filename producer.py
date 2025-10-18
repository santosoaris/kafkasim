from kafka import KafkaProducer
import json, time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

for i in range(10):
    message = {"event": f"message-{i}"}
    producer.send("demo-topic", message)
    print(f"Produced: {message}")
    time.sleep(1)

producer.flush()