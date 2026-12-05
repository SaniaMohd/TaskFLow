# TaskFlow

A containerized RESTful Task Manager API built with **FastAPI**, **SQLAlchemy**, **Pydantic**, and **PostgreSQL**, orchestrated with **Docker Compose**. It provides full CRUD (Create, Read, Update, Delete) task management backed by a persistent PostgreSQL database.

## Features

- **Full CRUD API:** Create, retrieve, update, and delete tasks with JSON request validation.
- **Automatic Schema Initialization:** Creates the `tasks` table in PostgreSQL automatically on application startup.
- **Database Startup Retry Logic:** Handles container startup ordering by retrying the PostgreSQL connection up to 10 times (every 2 seconds) with `pool_pre_ping=True`.
- **Containerized Multi-Service Setup:** Runs the FastAPI backend and PostgreSQL database together via Docker Compose with persistent volume storage.
- **Interactive API Docs:** Automatic Swagger UI (`/docs`) and ReDoc (`/redoc`) provided by FastAPI.

## Tech Stack

- **Backend:** Python 3.9, FastAPI
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Database:** PostgreSQL
- **Containerization:** Docker, Docker Compose

## Project Structure

```text
.
├── backend/
│   ├── app/
│   │   ├── __init__.py      # Package initializer
│   │   ├── database.py      # PostgreSQL engine, retry loop, and SessionLocal factory
│   │   ├── main.py          # FastAPI app, startup event, and CRUD routes
│   │   ├── models.py        # SQLAlchemy Task ORM model
│   │   └── schemas.py       # Pydantic TaskCreate validation schema
│   └── Dockerfile           # Python 3.9 container image definition
├── docker-compose.yml       # API and PostgreSQL service definitions
├── requirements.txt         # Python dependencies
└── README.md
```

## Database Schema

**Table:** `tasks`

| Column   | Type      | Constraints          |
| -------- | --------- | -------------------- |
| `id`     | `Integer` | Primary Key, Indexed |
| `title`  | `String`  | Task title           |
| `status` | `String`  | Current task status  |

## API Endpoints

Base URL: `http://localhost:8080`

| Method   | Endpoint           | Description         | Request Body                              | Response                                                        |
| -------- | ------------------ | ------------------- | ----------------------------------------- | --------------------------------------------------------------- |
| `GET`    | `/`                | Health check        | —                                         | `{"message": "Task Manager API running"}`                       |
| `GET`    | `/tasks`           | List all tasks      | —                                         | JSON array of task objects                                      |
| `POST`   | `/tasks`           | Create a new task   | `{"title": "string", "status": "string"}` | Created task object                                             |
| `PUT`    | `/tasks/{task_id}` | Update a task by ID | `{"title": "string", "status": "string"}` | Updated task object (`404` if not found)                        |
| `DELETE` | `/tasks/{task_id}` | Delete a task by ID | —                                         | `{"message": "Task deleted successfully"}` (`404` if not found) |

## Quick Start

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/)

### Run with Docker Compose

```bash
docker compose up --build
```

- **API:** `http://localhost:8080` (mapped to container port `8000`)
- **Swagger UI:** `http://localhost:8080/docs`
- **PostgreSQL:** `localhost:5432` (`db: tasks`, `user: admin`, `password: admin`)

### Stop Services

```bash
docker compose down
```

To also remove the persisted PostgreSQL volume (`postgres_data`):

```bash
docker compose down -v
```

## Example Usage

```bash
# Check API status
curl http://localhost:8080/

# Create a task
curl -X POST http://localhost:8080/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Build Dockerized API", "status": "in-progress"}'

# Get all tasks
curl http://localhost:8080/tasks

# Update a task
curl -X PUT http://localhost:8080/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Build Dockerized API", "status": "done"}'

# Delete a task
curl -X DELETE http://localhost:8080/tasks/1
```
