#!/usr/bin/env bash

# Ativa o ambiente virtual e inicia o servidor Uvicorn
SOURCE_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$SOURCE_DIR"

if [ ! -f ".env" ]; then
    echo "⚠️ Arquivo .env não encontrado. Copiando de .env.example..."
    cp .env.example .env
fi

echo "🚀 Iniciando servidor FastAPI com Agno..."
./.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
