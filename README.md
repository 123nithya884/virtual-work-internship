# Campus Events — Docker and CI Internship Task

A small Flask college-event portal packaged with Docker Compose and PostgreSQL. Students can add and browse events. The service exposes `/health`, which returns `ok`.

[![CI](https://github.com/123nithya884/virtual-work-internship/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/123nithya884/virtual-work-internship/actions/workflows/ci.yml)

## Architecture

```text
Browser -> Flask app container (port 8080) -> PostgreSQL container
                 |                               |
              /health                        named volume
                                             postgres_data
```

## Project files

- `app.py` — event list/form and health endpoint.
- `Dockerfile` — Python slim image; Gunicorn runs as a non-root user.
- `docker-compose.yml` — app and PostgreSQL with health check and named data volume.
- `tests/test_app.py` — tests for health, event listing and form submission.
- `.github/workflows/ci.yml` — tests and builds the Docker image on pushes and pull requests to `main`.

## Run locally

Requirements: Docker Desktop with Docker Compose.

1. Copy `.env.example` to `.env` and change the sample `DB_PASSWORD` to a local password.
2. Start the app and database: `docker compose up --build -d`
3. Open <http://localhost:8080> and add an event.
4. Check health: `curl http://localhost:8080/health` — it should return `ok`.
5. View containers: `docker ps`.
6. Stop containers while keeping database data: `docker compose down`. Events persist in the `postgres_data` volume. `docker compose down -v` also removes the database volume.

## Continuous integration

The GitHub Actions workflow checks out the code, sets up Python 3.12, installs dependencies, runs three automated tests, and builds the Docker image. CI checks changes automatically. CD would publish or deploy the app; this project does not configure deployment. No repository secrets are needed.

## CI failure and fix demonstration

On the separate `ci-demo` branch, [PR #1](https://github.com/123nithya884/virtual-work-internship/pull/1) first changed the event assertion to an incorrect expectation. GitHub Actions recorded the [failed run](https://github.com/123nithya884/virtual-work-internship/actions/runs/49600367772). The assertion was then corrected, and the [follow-up run passed](https://github.com/123nithya884/virtual-work-internship/actions/runs/49600579481). The demonstration PR is not merged; `main` remains green. Open each run link to view its check details and logs.

## Local runtime evidence

Add a screenshot of the running portal and the actual `docker ps` output after running it locally. Docker is not installed in the environment used to prepare this repository, so genuine local runtime evidence could not be captured here.

## Configuration and safety

The database password is read from `DB_PASSWORD`. `.env` is ignored by Git and must not be committed. `.env.example` contains only a replaceable sample value.
