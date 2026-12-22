# Docker full-stack form
Author: Veerbhadrasinh Jadeja

## Run
```sh
cp .env.example .env
# Set your Docker Hub username in .env before publishing
docker compose up --build -d --wait
curl http://localhost:3000/health
curl -H 'Content-Type: application/json' -d '{"name":"Veer"}' http://localhost:3000/process
docker compose ps
```
Open http://localhost:3000. The browser sends JSON to Express, which forwards it to Flask using Docker service DNS (backend:5000). Flask validates the name and returns a greeting. Data is processed in memory, not persisted. The backend has no host port. Both services run as unprivileged users on a shared bridge network.

## Publish
```sh
docker login
docker compose build
docker compose push
```
Set DOCKERHUB_USERNAME in .env first. Never commit credentials.

## Stop
```sh
docker compose down
```
Reference: https://github.com/Toto3107/flaskp . Original implementation created for this assignment, matching its name/JSON greeting contract. Assignment 2 was not supplied; the name form follows the reference. See Submission.docx and evidence for actual verification and publication status.
