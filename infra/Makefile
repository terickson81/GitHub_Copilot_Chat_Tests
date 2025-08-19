.PHONY: up down seed
up:
	docker compose up --build
down:
	docker compose down -v
seed:
	psql -h localhost -U postgres -d orders -f infra/seed.sql
