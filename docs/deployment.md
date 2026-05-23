# Deployment Guide

## Ubuntu Host

Minimum MVP host:

- 4 CPU
- 8 GB RAM
- 100 GB SSD

Recommended host:

- 8 CPU
- 16 GB RAM
- NVIDIA GPU if AI inference is colocated

## Docker Compose

```bash
cp .env.example .env
make up
```

Public routes are served through `http://localhost:8080`:

- `/api/users/`
- `/api/wardrobe/`
- `/api/recommendations/`
- `/api/images/`
- `/api/social/`
- `/api/marketplace/`
- `/api/donations/`
- `/api/notifications/`
- `/api/analytics/`

## Observability

```bash
docker compose --env-file .env --profile observability up -d
```

- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3001`

## Kubernetes

Use Helm for the full service set:

```bash
helm upgrade --install ewardrobe infra/helm/ewardrobe \
  --namespace ewardrobe \
  --create-namespace
```

Before production, replace secret values, configure an ingress controller, enable TLS, and move PostgreSQL/Redis/MinIO to managed or dedicated persistent deployments.
