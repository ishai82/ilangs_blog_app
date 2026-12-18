#!/usr/bin/env bash
# exit on error
set -o errexit

pip install poetry
poetry config virtualenvs.create false
poetry install --only main --no-root

python manage.py collectstatic --noinput
python manage.py migrate

if [[ -n "$DJANGO_SUPERUSER_USERNAME" && -n "$DJANGO_SUPERUSER_PASSWORD" && -n "$DJANGO_SUPERUSER_EMAIL" ]]; then
    python manage.py createsuperuser --noinput || true
fi