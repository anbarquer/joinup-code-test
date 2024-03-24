#!/bin/bash

set -e

static_folder="/joinup/static/"
mirations_folder="/authentication/migrations/"


echo "${mirations_folder}"
echo "Starting DEV server..."

python manage.py collectstatic --noinput
python manage.py makemigrations --noinput
python manage.py migrate
python manage.py loaddata joinup/fixtures/public.json

python -m gunicorn joinup.wsgi:application --workers 5 --log-level DEBUG --bind 0.0.0.0:8000 --timeout 120

