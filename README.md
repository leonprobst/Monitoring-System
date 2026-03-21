# Microservice Monitoring System

A lightweight monitoring system that simulates multiple services, tracks their health via heartbeats, and analyzes logs and error rates in real time.

---

## Features

* **Heartbeat Monitoring**
  Services send periodic heartbeats → system detects **UP/DOWN status**

* **Log Aggregation**
  Collects logs from multiple services (INFO / ERROR)

* **Error Tracking & Statistics**

  * Total error count per service
  * Errors in the last minute
  * Error rate (%)

* **Real-Time Status Endpoint**
  `/services` provides a complete overview:

  * Status (UP/DOWN)
  * Error metrics
  * Recent logs

* **Service Simulation**
  Multiple fake services run in parallel and simulate:

  * Different heartbeat intervals
  * Random failures
  * Varying error rates

* **Dockerized Setup**
  Full system runs via Docker Compose:

  * FastAPI backend
  * PostgreSQL database
  * Fake services

---

## Architecture

```
                +----------------------+
                |   Fake Services      |
                | (multiple threads)   |
                +----------+-----------+
                           |
                           | HTTP (Heartbeat / Logs)
                           v
                +----------------------+
                |     FastAPI API      |
                |  (Monitoring Logic)  |
                +----------+-----------+
                           |
                           | SQLAlchemy
                           v
                +----------------------+
                |    PostgreSQL DB     |
                +----------------------+
```

---

## Tech Stack

* **Backend:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Simulation:** Python Threads
* **Containerization:** Docker & Docker Compose

---

## Setup & Run

### 1. Clone the repository

```bash
git clone https://github.com/leonprobst/Monitoring-System
cd Portfolio-Projekt
```

---

### 2. Start the system

```bash
docker-compose up --build
```

---

### 3. Access the API

* API: http://localhost:8000

---

## Example Output

```json
{
  "service-a": {
    "status": "UP",
    "errors": 12,
    "errors_last_minute": 3,
    "error_rate_percent": 25.0,
    "logs": [
      {
        "level": "ERROR",
        "message": "simulated error",
        "timestamp": "2026-03-21T12:00:00"
      }
    ]
  }
}
```

---

## Key Concepts Demonstrated

* Microservice simulation
* Health monitoring via heartbeats
* Log aggregation and analysis
* Error rate calculation
* Concurrent service execution (threading)
* Clean separation of concerns (API, DB, logic)
* Containerized architecture

---

## Possible Improvements

* Alert system (e.g. Slack / Email notifications)
* Frontend dashboard
* Historical metrics & visualization
* Deployment to cloud (AWS / Azure / GCP)

---

## Notes

This project was built as a portfolio project to demonstrate backend, system design, and DevOps skills.
It focuses on building a realistic monitoring system with minimal dependencies and clear architecture.

---
