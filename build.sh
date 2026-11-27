#!/usr/bin/env bash
# Exit on error
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate --no-input

# Seed demo data unless explicitly disabled (ENABLE_DEMO_DATA=false)
if [ "${ENABLE_DEMO_DATA:-true}" = "true" ]; then
    echo "Seeding missing demonstration data..."
    python manage.py seed_demo_data
else
    echo "ENABLE_DEMO_DATA=false: skipping demo data seeding."
fi

# Automatically create custom superuser if DJANGO_SUPERUSER_PASSWORD is set in Render
if [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    echo "Creating superuser from environment variables..."
    python manage.py createsuperuser --noinput || true
fi
