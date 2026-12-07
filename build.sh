#!/usr/bin/env bash
# exit on error
set -o errexit

echo "1. Instalando dependencias..."
pip install -r requirements.txt

echo "2. Aplicando migraciones (Solo cambios nuevos)..."
flask db upgrade

echo "3. Verificando datos iniciales..."
flask seed

echo "Build finalizado correctamente."