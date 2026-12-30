# Foundation Architecture

## Initial Architecture

The application uses a modular monolith initially. FastAPI owns API modules and shared application services. A separate Celery worker will run document and future background processing without mixing CPU-intensive work into API requests.

```text
React Frontend
      |
      v
Nginx / Vite proxy
      |
      v
FastAPI API
      |
      +--> PostgreSQL (identity, metadata, conversations, access control)
      +--> Redis (cache, broker, coordination)
      +--> Qdrant (retrieval vectors)
      +--> MinIO (secure original documents)
```

## API Boundary

The foundation exposes versioned status and health routes. Domain routes must be added under `/api/v1` in later milestones.

## Data Boundary

PostgreSQL is the source of truth for users, roles, departments, documents, versions, permissions, conversations, and audit records. Qdrant contains retrieval vectors and non-authoritative retrieval metadata. Object storage contains original document files.

## Security Boundary

The foundation intentionally contains no authentication bypass and no mock production identity. The local development environment uses disposable credentials only. CORS origins, server-side settings, and container secrets must be replaced with deployment-approved values.

## Readiness Boundary

The readiness endpoint performs bounded TCP and HTTP probes. An unavailable dependency produces a degraded state and HTTP 503 rather than a success-shaped response.
