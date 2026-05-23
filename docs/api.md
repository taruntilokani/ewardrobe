# API Guide

Each service exposes:

- `GET /health/live`
- `GET /health/ready`
- `GET /metrics`
- `GET /docs`
- `GET /openapi.json`

Gateway route prefixes:

| Gateway Prefix | Service |
| --- | --- |
| `/api/users/` | `user-service` |
| `/api/wardrobe/` | `wardrobe-service` |
| `/api/recommendations/` | `recommendation-service` |
| `/api/images/` | `image-processing-service` |
| `/api/social/` | `social-service` |
| `/api/marketplace/` | `marketplace-service` |
| `/api/donations/` | `donation-service` |
| `/api/notifications/` | `notification-service` |
| `/api/analytics/` | `analytics-service` |
| `/auth/` | `keycloak` |

Example local request:

```bash
curl -H "Authorization: Bearer dev:demo:user" \
  http://localhost:8080/api/users/me
```
