#!/usr/bin/env bash
set -o errexit

python manage.py migrate --no-input

if [ "${ENABLE_DEMO_DATA:-false}" = "true" ]; then
    echo "ENABLE_DEMO_DATA=true: ensuring demonstration data exists..."
    python manage.py seed_demo_data
fi

if [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
    python manage.py createsuperuser --noinput || true
fi

exec gunicorn config.wsgi:application --bind "0.0.0.0:${PORT:-8000}"
