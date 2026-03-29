# 🚀 Kafka Streaming Data Pipeline (End-to-End)

## 📌 Overview

This project demonstrates a **real-time data pipeline** using Kafka, Python, and PostgreSQL.

It simulates a production-grade streaming system where data flows continuously from an API into a database via Kafka.

---

## 🏗️ Architecture

```text
API
 ↓
Producer (Python)
 ↓
Kafka (Topic: comments)
 ↓
Consumer (Python)
 ↓
PostgreSQL
```

---

## ⚙️ Tech Stack

* Python
* Kafka (Confluent)
* PostgreSQL
* Docker & Docker Compose
* Pandas
* SQLAlchemy

---

## 🔄 Workflow

### 1. Producer

* Fetches data from API
* Sends events to Kafka topic

### 2. Kafka

* Acts as a buffer/message broker
* Stores events temporarily

### 3. Consumer

* Reads events from Kafka
* Transforms data
* Loads into PostgreSQL

---

## 📂 Project Structure

```text
kafka_pipeline_project/
│── docker-compose.yml
│── README.md
│── requirements.txt
│
├── producer/
│   ├── producer.py
│   └── Dockerfile
│
├── consumer/
│   ├── consumer.py
│   └── Dockerfile
```

---

## 🚀 How to Run

### 1. Start Services

```bash
docker compose up --build
```

---

### 2. Services Started

* Kafka → port 9092
* PostgreSQL → port 5433
* Producer & Consumer containers

---

### 3. Verify Data

```bash
psql -h localhost -p 5433 -U postgres
```

```sql
SELECT COUNT(*) FROM comments_kafka;
```

---

## 🧠 Key Concepts Learned

* Event-driven architecture
* Kafka producer/consumer model
* Streaming vs batch processing
* Docker containerization
* Distributed system basics

---

## ⚠️ Limitations

* No schema validation
* No deduplication
* No fault retry logic

---

## 📈 Future Improvements

* Add Kafka partitions & scaling
* Implement consumer groups
* Add Airflow scheduling
* Add Spark streaming
* Add monitoring (Prometheus/Grafana)

---

## ❓ Why Kafka?

Kafka is used to decouple data producers and consumers.

- Enables real-time data processing
- Provides fault tolerance (data is not lost if consumer fails)
- Allows scalability with multiple consumers

---

## ⚠️ Challenges Faced

- Docker networking issues (`localhost` vs `kafka`/`db`)
- Kafka connection errors during setup
- Handling duplicate data in PostgreSQL
- Managing container dependencies

---

## 🧠 Internal Working

- Producer sends messages to Kafka topic
- Kafka stores messages using offsets
- Consumer reads messages sequentially from offsets
- Data is processed and stored in PostgreSQL

---

## 📈 Future Improvements

- Add data deduplication (upsert logic)
- Implement schema validation
- Add Airflow for scheduling
- Add Spark for large-scale processing
- Add monitoring (Prometheus/Grafana)

## 👨‍💻 Author

Ashish Ashish
