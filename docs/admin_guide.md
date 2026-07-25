# SalesOS AI — Administration & Deployment Guide

## 1. Overview
This guide provides system administrators and DevOps engineers with instructions to deploy, configure, and maintain the SalesOS AI platform in a production environment.

## 2. Infrastructure Requirements
- **Docker & Docker Compose**: v2.20+
- **PostgreSQL**: v17+ (Neon supported)
- **Redis**: v7+ (For Celery queues and caching)
- **Qdrant**: Vector database for RAG context.
- **LLM API Keys**: Gemini, OpenAI, or Claude.

## 3. Environment Configuration
Create a `.env` file in the root directory:
```env
# Database
DATABASE_URL=postgresql+asyncpg://user:pass@host/db

# Auth
SECRET_KEY=your_secure_secret_key
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# AI Providers
GEMINI_API_KEY=your_api_key

# Infrastructure
REDIS_URL=redis://redis:6379/0
QDRANT_HOST=qdrant
QDRANT_PORT=6333
```

## 4. Deployment (Docker Compose)
To launch the entire platform from a clean environment:
```bash
git clone <repository_url>
cd salesos-ai
docker compose up --build -d
```
The stack includes:
- `backend` (FastAPI) on port 8000
- `frontend` (Next.js) on port 3000
- `worker` (Celery)
- `postgres`, `redis`, `qdrant` (if not using managed cloud services)

## 5. Database Migrations
Migrations run automatically on startup via the `backend` container's entrypoint script.
To run them manually:
```bash
docker compose exec backend alembic upgrade head
```

## 6. Health & Monitoring
Check system health using the readiness probe:
```bash
curl http://localhost:8000/api/v1/health/ready
```
This checks PostgreSQL, Redis, and Qdrant connectivity.
