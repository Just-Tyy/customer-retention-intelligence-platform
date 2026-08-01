# Docker Deployment Guide

## Files

Place these files in the project root:

```text
Dockerfile
docker-compose.yml
```

## Before building

Confirm that the project root contains:

```text
requirements.txt
.env
app/
dashboard/
artifacts/
data/
```

The `.env` file must contain valid local credentials and must not be committed.

## Build both services

```bash
docker compose build
```

## Start the platform

```bash
docker compose up -d
```

## Open the applications

FastAPI:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

Streamlit dashboard:

```text
http://localhost:8501
```

## View service status

```bash
docker compose ps
```

## View logs

All services:

```bash
docker compose logs -f
```

API only:

```bash
docker compose logs -f api
```

Dashboard only:

```bash
docker compose logs -f dashboard
```

## Stop the platform

```bash
docker compose down
```

## Rebuild after dependency or code changes

```bash
docker compose down
docker compose build --no-cache
docker compose up -d
```

## Validate inside Docker

```bash
docker compose exec api python -m compileall app dashboard src scripts
```

## Important configuration

Inside Docker, the dashboard reaches FastAPI through:

```text
API_BASE_URL=http://api:8000
```

The hostname `api` is the Docker Compose service name. Do not use
`127.0.0.1:8000` for container-to-container communication.

## Health check note

The API health check currently requests:

```text
GET /
```

This assumes the root endpoint returns a successful HTTP response. If the
project uses a dedicated health endpoint instead, update the URL in
`docker-compose.yml`.
