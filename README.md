🧠 Architectural Breakdown: What We Built & Why
This system was engineered to solve the "Timeout Problem"—preventing the main web server from freezing or dropping client connections when processing massive files (e.g., 100k-row CSVs).

1. The API (FastAPI)

What it does: Acts as the front door. It receives the file, generates a UUID ticket, saves a "Pending" note in the database, sends the processing job to the queue, and instantly responds to the user.

Why it's used: Chosen for its native asynchronous support, exceptional speed, and auto-generated OpenAPI (Swagger) documentation.

2. The State Manager (PostgreSQL + SQLAlchemy)

What it does: Acts as the permanent ledger, safely storing the task_id, status, and error_messages.

Why it's used: PostgreSQL provides ACID-compliant relational data storage. SQLAlchemy ORM prevents SQL injection and allows database tables to be maintained as clean Python classes.

3. The Message Broker (Redis)

What it does: Acts as the lightning-fast intermediary. It holds onto the messages from the API until a background worker is ready to process them.

Why it's used: Because Redis stores data in-memory (RAM), it can handle massive spikes in traffic without losing tasks, ensuring reliable communication between decoupled services.

4. The Asynchronous Worker (Celery)

What it does: The heavy lifter. It runs in a completely separate process, watching Redis for new tasks, executing the heavy data processing, and updating the database upon completion or failure.

Why it's used: Offloading heavy computation ensures the FastAPI server remains unblocked and highly available to handle thousands of concurrent incoming HTTP requests.

5. The Orchestrator (Docker & Docker Compose)

What it does: Packages the entire application and its infrastructure into standardized, isolated containers connected via a private Docker network.

Why it's used: Eliminates the "it works on my machine" problem, ensuring exact environment parity across local development and cloud production servers.

✨ Key Features
Non-Blocking API: Endpoints instantly return a task_id for background tracking.

Fault Tolerance: Robust try/except error handling. If the worker encounters corrupted data, it safely catches the exception, closes the database connection, and logs the specific error message to the database for the client to retrieve.

Single-Command Deployment: The entire 4-container network (API, Worker, DB, Broker) spins up simultaneously via Docker Compose.

🚀 How to Run Locally
You only need Docker installed on your machine to run this architecture.

Clone the repository:

Start the infrastructure:

Access the interactive API documentation (Swagger UI) at:
http://localhost:8000/docs

📡 API Endpoints
POST /upload: Upload a file to trigger the background processing job. Returns a TaskResponse JSON object.

GET /tasks/{task_id}: Retrieve the current status (Pending, Complete, Failed) and any potential error messages.