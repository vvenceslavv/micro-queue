# Micro Queue Service

A high-performance, asynchronous task queue and metrics API built natively with Python, FastAPI, and Asyncio. This project implements a lightweight version of a distributed task queue but runs entirely in-memory using an optimized Worker Pool pattern.

## Architecture & Design

This project follows Clean Architecture principles to decouple infrastructure from core business logic:

* **Asynchronous Worker Pool (app/core/queue.py):** Uses asyncio.Queue to dispatch tasks to a configurable number of concurrent background workers, avoiding memory overflow.
* **API Layer (app/api/v1/endpoints.py):** Implements the CQRS pattern. Commands (submitting a task) are strictly separated from Queries (polling task status).
* **Graceful Shutdown (app/main.py):** Uses FastAPI's lifespan event handler to ensure all ongoing tasks finish processing cleanly before the server terminates upon receiving system signals (SIGTERM/Ctrl+C).

---

## Installation & Setup (Local)

Follow these steps to clone and run the project locally using Windows PowerShell:

### 1. Environment Activation
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
