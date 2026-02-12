# Event Driven User Activity Tracking Service

## Overview
This project implements an event-driven architecture to track user activities using RabbitMQ.  
It demonstrates asynchronous communication between microservices.

## Architecture
Client → Producer API → RabbitMQ → Consumer → PostgreSQL

## Tech Stack
- Python FastAPI (Producer)
- RabbitMQ Message Broker
- Python Consumer Worker
- PostgreSQL Database
- Docker & Docker Compose

## Features
- REST API for event ingestion
- Message queue for decoupled processing
- Asynchronous event handling
- Persistent storage
- Containerized deployment
- Automatic service orchestration

## How to Run

### Start system
docker-compose up --build

### Stop system
docker-compose down

## API Endpoint
POST /events

Example request:

{
  "user_id": "101",
  "event_type": "login",
  "timestamp": "2025-01-01T10:00:00",
  "metadata": {
    "device": "mobile"
  }
}

## RabbitMQ Dashboard
http://localhost:15672  
guest / guest

## Database
Table: user_activity

## Flow
1 Producer receives event
2 Message published to RabbitMQ
3 Consumer reads message
4 Event stored in PostgreSQL

## Author
saraswathi
