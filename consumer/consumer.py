from kafka import KafkaConsumer
import json
import pandas as pd
from sqlalchemy import create_engine

consumer = KafkaConsumer(
    'comments',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='my-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

engine = create_engine("postgresql://postgres:postgres@localhost:5433/postgres")

print("Consumer started...")

for message in consumer:
    data = message.value
    
    df = pd.DataFrame([data])
    df["ingestion_time"] = pd.Timestamp.now()
    
    df.to_sql("comments_kafka", engine, if_exists='append', index=False)
    
    print("Inserted:", data["id"])