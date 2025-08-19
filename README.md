# Copilot Testbed (Python + Java + TypeScript)

A mono-repo to exercise GitHub Copilot Chat across three languages and a realistic stack:
- **Python FastAPI (py-analytics)** — analytics API with Redis caching
- **Java Spring Boot (java-orders)** — orders API with Postgres + RabbitMQ
- **TypeScript Next.js (ts-portal)** — web dashboard consuming APIs

## Quickstart (Dev)
1) Install Docker & Docker Compose
2) `docker compose up --build`
3) Visit:
   - Orders API: http://localhost:8080/api/orders
   - Analytics API: http://localhost:8000/analytics/metrics
   - Portal: http://localhost:3000

## Seeding Data
- To seed the DB after compose is up:
  ```bash
  psql -h localhost -U postgres -d orders -f infra/seed.sql
  ```

## Projects
- `services/py-analytics`: FastAPI service offering `/analytics/metrics` and `/analytics/anomalies`
- `services/java-orders`: Spring Boot service with `/api/orders` for GET/POST
- `services/ts-portal`: Next.js app showing metrics on the homepage

## Contracts & Prompts
- OpenAPI contract: `contracts/openapi.yaml`
- Copilot prompts: `contracts/copilot-prompts.md`

## CI
- GitHub Actions workflow runs Java build, Python tests, and TypeScript build: `.github/workflows/ci.yml`

> This repo is intentionally “moderately complex” to test Copilot Chat features like code generation, refactoring, debugging, and cross-service reasoning.
