# Enterprise AI Employee Assistant

Winfo AI Assist is an enterprise knowledge-management and employee-support platform. This repository currently contains the verified project foundation for Milestone 1.

Milestone 1 provides the development environment, service dependencies, FastAPI shell, React shell, Docker configuration, initial health APIs, tests, and project documentation. Document ingestion, RAG, authentication, chat, and administration are intentionally not implemented yet.

## Technology Baseline

| Component | Technology |
|---|---|
| Backend | Python 3.12, FastAPI, Pydantic, SQLAlchemy, Alembic |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS, TanStack Query |
| Relational database | PostgreSQL 17 |
| Vector database | Qdrant |
| Cache and broker | Redis 7 |
| Object storage | MinIO |
| Worker framework | Celery foundation |
| Containers | Docker Compose |

## Repository Layout

```text
backend/          FastAPI application, migrations, and tests
frontend/         React and TypeScript application
infrastructure/   Deployment and operations assets
docs/             Architecture and operational documentation
.devcontainer/    GitHub Codespaces/dev container configuration
docker-compose.yml
.env.example
```

## Codespaces Setup

Open this repository in GitHub Codespaces. The dev container configuration provides Python 3.12, Node.js 24, Docker-in-Docker, and forwards the development ports.

Create local environment values:

```bash
cp .env.example .env
```

Change all `change-me` credentials before any deployment beyond local disposable development.

## Start the Full Stack

```bash
docker compose up --build
```

Service URLs:

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend | http://localhost:8000 |
| API status | http://localhost:8000/api/v1/status |
| API liveness | http://localhost:8000/health/live |
| API readiness | http://localhost:8000/health/ready |
| PostgreSQL | localhost:5432 |
| Qdrant | http://localhost:6333/dashboard |
| Redis | localhost:6379 |
| MinIO API | http://localhost:9000 |
| MinIO console | http://localhost:9001 |

Stop the stack:

```bash
docker compose down
```

Remove disposable data volumes:

```bash
docker compose down -v
```

## Run Locally Outside Docker

Backend:

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:

```bash
cd frontend
npm ci
npm run dev -- --host 0.0.0.0
```

Start infrastructure only:

```bash
docker compose up -d postgres redis qdrant minio
```

## Tests

Backend tests:

```bash
cd backend
pytest
```

Backend lint and types:

```bash
cd backend
ruff check .
mypy app
```

Frontend tests:

```bash
cd frontend
npm test
npm run lint
npm run build
```

Compose validation:

```bash
docker compose config
```

## Health Semantics

- `/health/live` verifies that FastAPI is running.
- `/health/ready` verifies PostgreSQL, Redis, Qdrant, and MinIO connectivity.
- Readiness returns HTTP 503 while any required foundation service is unavailable.

## Milestone Boundaries

Milestone 1 is complete only after the foundation tests and service health checks pass. Milestone 2 must not begin until the repository owner approves the Milestone 1 verification result.
