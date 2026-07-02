<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1a2e,100:0f6e56&height=180&section=header&text=Bulk%20Data%20Importer&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Async%20Microservice%20%7C%20FastAPI%20%7C%20Celery%20%7C%20Redis%20%7C%20Docker&descAlignY=58&descSize=16" width="100%"/>

</div>

A production-grade asynchronous ingestion service built to solve the **Timeout Problem** - preventing the main web server from freezing or dropping client connections when processing massive files like 100k-row CSVs. The architecture fully decouples the upload lifecycle from the processing pipeline, keeping the API non-blocking under any load.

---

## Architecture Overview

```
Client uploads file
        |
        v
FastAPI (generates UUID ticket, saves "Pending" to DB, sends job to queue)
        |
        v
Redis (holds the job until a worker is ready)
        |
        v
Celery Worker (heavy processing in a separate process)
        |
        v
PostgreSQL (updates task status: Pending / Complete / Failed)
        |
        v
Client polls GET /tasks/{task_id} for result
```

All four services run as isolated containers on a private Docker network, spun up with a single `docker compose up` command.

---

## Component Breakdown

### The API - FastAPI
Acts as the front door. Receives the file, generates a UUID ticket, saves a `Pending` record to the database, pushes the job to the queue, and instantly responds to the client - without waiting for processing to finish.

Chosen for its native async support, exceptional speed, and auto-generated OpenAPI/Swagger documentation.

### The State Manager - PostgreSQL + SQLAlchemy
Acts as the permanent ledger. Safely stores `task_id`, `status`, and `error_messages` for every job.

PostgreSQL provides ACID-compliant relational storage. SQLAlchemy ORM prevents SQL injection and keeps database tables as clean Python classes.

### The Message Broker - Redis
Acts as the lightning-fast intermediary. Holds jobs from the API until a background worker is ready to process them.

Redis stores data in-memory (RAM), handling massive traffic spikes without losing tasks and ensuring reliable communication between decoupled services.

### The Async Worker - Celery
The heavy lifter. Runs in a completely separate process, watches Redis for new tasks, executes the data processing, and updates the database on completion or failure.

Offloading heavy computation to Celery ensures FastAPI stays unblocked and available to handle thousands of concurrent HTTP requests.

### The Orchestrator - Docker & Docker Compose
Packages the entire application into standardized, isolated containers connected via a private Docker network.

Eliminates the "it works on my machine" problem and ensures exact environment parity between local development and production.

---

## Key Features

**Non-Blocking API** - Endpoints instantly return a `task_id`. The client never waits for processing to finish.

**Fault Tolerance** - Robust `try/except` error handling throughout the worker. If corrupted data is encountered, the worker catches the exception, closes the database connection cleanly, and logs the specific error message to the database for the client to retrieve.

**Single-Command Deployment** - The entire 4-container network (API, Worker, DB, Broker) spins up simultaneously via Docker Compose.

**Self-Documenting API** - Interactive Swagger UI available at `/docs` with no extra configuration.

---

## Getting Started

The only requirement is **Docker**.

```bash
# Clone the repo
git clone https://github.com/NickH12/bulk-data-importer
cd bulk-data-importer

# Start the entire 4-container infrastructure
docker compose up
```

Access the interactive API docs at: `http://localhost:8000/docs`

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload a file and trigger background processing. Returns a `TaskResponse` with a `task_id`. |
| GET | `/tasks/{task_id}` | Retrieve current status (`Pending`, `Complete`, `Failed`) and any error messages. |

---

## Tech Stack

| Component | Tool |
|---|---|
| API Framework | FastAPI |
| Task Queue | Celery |
| Message Broker | Redis |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Containerization | Docker + Docker Compose |

---

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f6e56,100:1a1a2e&height=120&section=footer" width="100%"/>
</div>
