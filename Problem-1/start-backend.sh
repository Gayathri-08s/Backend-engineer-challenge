#!/usr/bin/env bash
set -e
docker-compose up --build -d
echo "Services starting... give Postgres ~5-10 seconds to be fully ready."
echo "Then open http://127.0.0.1:8000/docs to view API docs."
