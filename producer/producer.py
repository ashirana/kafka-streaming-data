from kafka import KafkaProducer
import json
import requests

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

url = "https://jsonplaceholder.typicode.com/comments"
data = requests.get(url).json()

for record in data:
    producer.send("comments", record)

producer.flush()

print("Data sent to Kafka")