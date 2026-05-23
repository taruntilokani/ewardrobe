FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/backend/src:/app

WORKDIR /app

RUN addgroup --system ewardrobe && \
    adduser --system --ingroup ewardrobe --home /app ewardrobe

COPY backend/pyproject.toml /app/backend/pyproject.toml
COPY backend/src /app/backend/src
RUN pip install --no-cache-dir /app/backend

COPY backend/services /app/services

ARG SERVICE_MODULE=user_service
ENV SERVICE_MODULE=${SERVICE_MODULE}

USER ewardrobe
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/live', timeout=2)"

CMD ["sh", "-c", "uvicorn services.${SERVICE_MODULE}.app.main:app --host 0.0.0.0 --port 8000"]

