# Kubernetes Migration

## Sequence

1. Build and push one backend image that can run any service through `SERVICE_MODULE`.
2. Create namespace, config, and secrets.
3. Deploy PostgreSQL, Redis, MinIO, and Keycloak or connect managed equivalents.
4. Install the Helm chart.
5. Enable ingress and TLS.
6. Add HPA rules based on CPU, memory, and request metrics.
7. Add ArgoCD for GitOps promotion.

## Helm

```bash
helm template ewardrobe infra/helm/ewardrobe
helm upgrade --install ewardrobe infra/helm/ewardrobe --namespace ewardrobe --create-namespace
```

## Scaling Notes

- Scale API services horizontally first.
- Keep image processing separate from general API pods once model inference becomes heavy.
- Add GPU node pools only for AI workloads that need them.
- Keep gateway replicas at two or more in production.
