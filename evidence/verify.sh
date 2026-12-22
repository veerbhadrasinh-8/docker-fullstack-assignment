#!/bin/sh
cd "$(dirname "$0")/.."
set -x
docker compose ps
curl -s http://localhost:3000/health
curl -s -H 'Content-Type: application/json' -d '{"name":"Veer"}' http://localhost:3000/process
curl -s -o /dev/null -w '\nInvalid name HTTP %{http_code}\n' -H 'Content-Type: application/json' -d '{"name":""}' http://localhost:3000/process
