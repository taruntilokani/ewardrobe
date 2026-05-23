COMPOSE ?= docker compose

.PHONY: up down logs ps test-backend lint-backend build smoke

up:
	$(COMPOSE) --env-file .env up -d --build

down:
	$(COMPOSE) --env-file .env down

logs:
	$(COMPOSE) --env-file .env logs -f --tail=100

ps:
	$(COMPOSE) --env-file .env ps

build:
	$(COMPOSE) --env-file .env build

test-backend:
	cd backend && python -m pytest

lint-backend:
	cd backend && python -m ruff check .

smoke:
	curl -fsS http://localhost:8080/health/live

