FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    AEGIS_ENV=development

WORKDIR /app

COPY pyproject.toml ./
RUN pip install --no-cache-dir .

COPY aegis ./aegis
COPY apps ./apps
COPY config ./config
COPY main.py ./main.py

RUN useradd --create-home --shell /usr/sbin/nologin aegis \
    && chown -R aegis:aegis /app

USER aegis

EXPOSE 8000

CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
