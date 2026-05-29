#!/usr/bin/env bash
# exit on error
set -o errexit

# Instalar dependencias
pip install -r requirements.txt

# Recopilar archivos estáticos (imágenes, CSS)
python manage.py collectstatic --no-input

# Aplicar migraciones de base de datos
python manage.py migrate