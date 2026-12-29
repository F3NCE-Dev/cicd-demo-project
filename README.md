# CI/CD Demo Project

![Python](https://img.shields.io/badge/Python-3.12.6+-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.168.3+-009688?style=for-the-badge&logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Dockerized-2496ED?style=for-the-badge&logo=docker)
[![GHCR](https://img.shields.io/badge/GHCR-Packages-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/F3NCE-Dev?tab=packages)

A demonstration backend project which shows a clean CI/CD workflow: isolated testing, container registry publishing (GHCR), split Compose configs, and automated smoke-test deployments.

## 🛠️ Tech Stack

### Backend

- **Python 3.12**
- **FastAPI**
- **SQLAlchemy (Async ORM)**
- **Alembic**
- **Pydantic**
- **Uvicorn**

### Database
- **PostgreSQL 15**
- **asyncpg (or aiosqlite for local development)**

### Tests
- **pytest-asyncio**
- **httpx**

### Containers
- **Docker**
- **Docker Compose (base + production override)**

### CI/CD

- **GitHub Actions**
- **GitHub Container Registry (GHCR)**

## 🌱 Branching Strategy

| Branch | Role | CI Behavior |
|---|---|---|
| `dev` | Active development & feature integration | Runs tests only (`pytest`). No image push to GHCR. |
| `main` | Default branch; stabilization & review | Runs tests, builds image, pushes to GHCR (`:main`, `:<sha>`). |
| `prod` | Release branch (protected, PR-only) | Runs tests, builds image, pushes to GHCR (`:prod`, `:<sha>`), then triggers `deploy-to-prod`. |

## CI/CD Pipeline

1. **CI (`ci.yml`)**
   - Spins up PostgreSQL with a healthcheck and runs the `pytest` suite.
   - Builds and pushes Docker images to GHCR **only** on pushes to `main` and `prod` (skipping `dev` to avoid registry clutter and save Action minutes).

2. **Deploy to Test (`deploy-to-test.yml`)**
   - Triggered manually via `workflow_dispatch`.
   - Allows selecting a published image tag (`main`, `prod`) and explicitly blocks `dev`.
   - Uses `docker-compose.yml` + `docker-compose.prod.yml` to pull the pre-built image, start the stack, and run a `/health` smoke test (printing container logs on failure).

3. **Deploy to Production (`deploy-to-prod.yml`)**
   - Triggered automatically via `workflow_run` **after** `CI` succeeds on the `prod` branch (prevents race conditions where deploy tries to pull an image before CI finishes pushing it).
   - Also supports manual `workflow_dispatch` with an optional `image_tag` (e.g., a previous commit SHA) for rollbacks.

> **Note on deployment scope:** The deploy workflows currently run inside ephemeral `ubuntu-latest` GitHub runners to verify container startup, image pulling, and `/health` readiness. In a real production setup, the final pull/up step would target a remote VPS via SSH or a self-hosted runner.

## ⚙️ Local Installation

### Prerequisites

- Python 3.12+ (for backend development)
- Poetry (for dependency management)
- Git
- Docker (recommended)

### Cloning the repository

```bash
git clone https://github.com/F3NCE-Dev/cicd-demo-project.git
cd cicd-demo-project
```

## 🐳 Running with Docker (Recommended)

Make sure Docker is installed and running

```bash
docker-compose up --build
```

## 💻 Running Locally (Development)

```bash
cd backend

poetry install

poetry run uvicorn app.main:app
```

### Access the application

- Backend (FastAPI): <http://localhost:8000>

## 📌 Key Deployment Configuration
- **Port separation:** The app always listens on port `8000` inside the container; external port mapping is controlled via `APP_PORT` in Compose and workflow `env`.
- **Compose override:** `docker-compose.yml` holds the base stack (`pg`, `volumes`, network), while `docker-compose.prod.yml` swaps the local build for the pre-built GHCR `image:`.
