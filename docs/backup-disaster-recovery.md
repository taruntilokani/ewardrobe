# Backup And Disaster Recovery

## Backup Targets

- PostgreSQL: daily logical dump plus point-in-time recovery when WAL archiving is enabled.
- MinIO: bucket replication or scheduled object sync to a second storage target.
- Keycloak: realm export plus PostgreSQL backup.
- Grafana: provisioned dashboards are stored in Git; runtime state should be backed up if edited in the UI.

## Suggested MVP Commands

```bash
docker compose exec postgres pg_dump -U ewardrobe ewardrobe > backups/ewardrobe.sql
docker compose exec postgres pg_dump -U ewardrobe keycloak > backups/keycloak.sql
```

## Recovery Order

1. Restore PostgreSQL databases.
2. Restore MinIO objects.
3. Start Keycloak and verify realm import/state.
4. Start backend services.
5. Start API gateway.
6. Run smoke tests for authentication, wardrobe upload, recommendations, marketplace, and donation flows.

## Recovery Targets

- MVP RPO: 24 hours.
- MVP RTO: 4 hours.
- Production target: define per market and payment-provider obligations.
