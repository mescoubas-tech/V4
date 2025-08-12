#!/usr/bin/env bash
set -e
HOST=${HOST:-0.0.0.0}
PORT=${PORT:-8080}
LOG_LEVEL=${LOG_LEVEL:-info}
python -m uvicorn app.main:app --host ${HOST} --port ${PORT} --log-level ${LOG_LEVEL} --proxy-headers --forwarded-allow-ips='*'
