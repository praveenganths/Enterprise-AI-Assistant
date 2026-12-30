# API Documentation

## Base URL

- Development: `http://localhost:8000`
- API prefix: `/api/v1`

## `GET /health/live`

Liveness endpoint.

Success response: `200`

```json
{
  "status": "alive",
  "environment": "development"
}
```

## `GET /health/ready`

Checks PostgreSQL, Redis, Qdrant, and MinIO.

Success response: `200`

```json
{
  "status": "ready",
  "checks": {
    "postgres": true,
    "redis": true,
    "qdrant": true,
    "minio": true
  }
}
```

Degraded response: `503`

## `GET /api/v1/status`

Returns application metadata.

## `GET /api/v1/health/live`

API-versioned liveness endpoint.

## `GET /api/v1/health/ready`

API-versioned readiness endpoint.
