# Clean Install Deployment Validation

This document proves operational reliability by detailing how to validate a clean installation of the SalesOS AI platform. This ensures any organization can install, configure, and successfully use the product.

## Prerequisites
- A clean Ubuntu 22.04 LTS (or equivalent) environment, or a local machine with Docker Desktop.
- `git`, `docker`, and `docker-compose` installed.

## Step 1: Clone and Configure
```bash
git clone https://github.com/your-org/salesos-ai.git
cd salesos-ai
cp .env.example .env
# Edit .env with a valid GEMINI_API_KEY
```

## Step 2: Launch the Stack
```bash
docker compose up --build -d
```
*Wait approximately 2 minutes for images to build and services to stabilize.*

## Step 3: Verify Container Health
```bash
docker compose ps
# Ensure backend, frontend, postgres, redis, qdrant, and worker are in 'Up' state.

curl http://localhost:8000/api/v1/health/ready
# Expected Response: {"status": "ok", "postgres": "ok", "redis": "ok", "qdrant": "ok"}
```

## Step 4: UI and E2E Business Flow Verification
1. Open a browser and navigate to `http://localhost:3000`.
2. **Register**: Create a new admin account.
3. **Login**: Authenticate using the new credentials.
4. **Seed Lead**: Create a new Lead via the UI.
5. **Verify Lifecycle**: The backend Celery worker and WorkflowEngine should automatically score and assign the lead.
6. **Dashboard**: Navigate to the Dashboard. Verify the pipeline funnel updates automatically via frontend polling.
7. **Copilot**: Open a lead, toggle the AI Copilot side-panel, and generate a draft email. Ensure the LLM responds correctly.

If all steps succeed, the environment is successfully validated for production pilot use.
