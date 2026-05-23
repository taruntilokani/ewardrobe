# E-Wardrobe

E-Wardrobe is a client-server starter platform for a Flutter wardrobe app, FastAPI service fleet, AI recommendation expansion, social workflows, marketplace flows, donation tracking, and Kubernetes-ready deployment.

## What Is Included

- Flutter mobile client scaffold with wardrobe capture, offline storage hook, and recommendation UI.
- FastAPI microservice shells for users, wardrobe, recommendations, images, social, marketplace, donations, notifications, and analytics.
- Shared backend package for settings, JWT/Keycloak authentication, RBAC, health checks, and metrics.
- Docker Compose platform with NGINX gateway, PostgreSQL, Redis, MinIO, Keycloak, Prometheus, Grafana, Loki, and Tempo.
- Kubernetes starter manifests and a Helm chart for rendering the service fleet.
- GitHub Actions CI with backend tests, image builds, Flutter analysis, and Trivy scanning.
- Deployment, security, backup, and disaster recovery notes in `docs/`.

## Local Quick Start

```bash
cp .env.example .env
make up
curl http://localhost:8080/health/live
```

For local API calls while `EWARDROBE_AUTH_MODE=dev`, use a development bearer token:

```bash
curl -H "Authorization: Bearer dev:demo:user" http://localhost:8080/api/users/me
```

Use observability services with:

```bash
docker compose --env-file .env --profile observability up -d
```

Grafana is published on `http://localhost:3001` when the observability profile is enabled.

## Backend Development

```bash
cd backend
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Mobile Development

```bash
cd mobile
flutter create . --platforms=android,ios
flutter pub get
flutter run --dart-define=API_BASE_URL=http://localhost:8080
```

## Kubernetes

Plain starter manifests live in `infra/k8s`. Helm is the preferred scalable path:

```bash
helm upgrade --install ewardrobe infra/helm/ewardrobe --namespace ewardrobe --create-namespace
```
