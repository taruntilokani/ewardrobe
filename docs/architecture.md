# Architecture

Generated from the E-Wardrobe client-server platform target dated 2026-05-22.

## Runtime Shape

Mobile clients call the public API gateway. The gateway proxies only approved routes to private backend services. Backend services use PostgreSQL for relational data, Redis for cache/queues, MinIO for image objects, and Keycloak for OAuth2/JWT identity.

```text
Flutter app -> NGINX API Gateway -> FastAPI services -> PostgreSQL / Redis / MinIO
                                      |
                                      -> Keycloak JWT verification
```

## Services

- `user-service`: profiles, preferences, settings, admin user views.
- `wardrobe-service`: clothing items, categories, outfit history, favorites.
- `recommendation-service`: rule-based recommendations now, AI scoring later.
- `image-processing-service`: upload analysis, color detection, future YOLO/OpenCV classification.
- `social-service`: feed, follow graph, likes, comments, moderation.
- `marketplace-service`: sell, buy, rent listing workflows.
- `donation-service`: NGO selection and donation history.
- `notification-service`: push/email queue entrypoint.
- `analytics-service`: product and recommendation analytics events.

## Networks

The Compose file defines a public network for `api-gateway` and an internal private network for all data stores and services. PostgreSQL, Redis, MinIO, and service containers are not directly published.

## AI Expansion

Phase 1 recommendation endpoints return deterministic rule-based scoring. Phase 2 should connect image metadata from `image-processing-service`. Phase 3 should add user behavior features, trend embeddings, and model monitoring.
