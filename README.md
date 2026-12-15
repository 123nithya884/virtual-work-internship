# Campus Events — Docker Internship Task

A small Flask college-event portal packaged with Docker Compose and PostgreSQL. It supports adding events, persists records in PostgreSQL, and exposes a health endpoint at `/health` that returns `ok`.

## Architecture

```text
Browser -> Flask app container (port 8080) -> PostgreSQL container
                 |                               |
             /health                          named volume
                                             postgres_data
```

## Files

- `app.py` — event listing/form and `/health` endpoint.
- `Dockerfile` — Python slim image, installs dependencies and runs Gunicorn as a non-root user.
- `docker-compose.yml` — app plus PostgreSQL with health check and persistent named volume.
- `.env.example` — sample environment variable; copy it to `.env` and change the local password before starting.
- `.dockerignore` — keeps local secrets and unnecessary files out of the Docker build context.

## Run locally

Requirements: Docker Desktop with Docker Compose.

1. Copy `.env.example` to `.env` and replace the sample `DB_PASSWORD` value with a local password.
2. Start the app and database:

   ```bash
   docker compose up --build -d
   ```

3. Open <http://localhost:8080>. Add an event using the form.
4. Check the health endpoint; it should return `ok`:

   ```bash
   curl http://localhost:8080/health
   ```

5. View running containers:

   ```bash
   docker ps
   ```

6. Stop the containers while preserving database data:

   ```bash
   docker compose down
   ```

   Start again with `docker compose up -d`; saved events remain in the `postgres_data` volume. To remove the database data too, use `docker compose down -v`.

## Screenshot and container output

Add a screenshot of the running portal in this section and paste the actual `docker ps` output after running the commands above. Docker is not installed in the environment used to prepare this repository, so I could not create genuine local runtime screenshots or container output here.

## Configuration and safety

The database password is read from the `DB_PASSWORD` environment variable. The real `.env` file is ignored by Git and must not be committed. `.env.example` contains only a replaceable sample value.


## CI/CD workflow

[![CI](https://github.com/123nithya884/virtual-work-internship/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/123nithya884/virtual-work-internship/actions/workflows/ci.yml)

The GitHub Actions workflow in `.github/workflows/ci.yml` runs on pushes to `main` and pull requests targeting `main`. It checks out the code, installs Python dependencies, runs three automated tests, and builds the Docker image. This is continuous integration (CI): it checks every change automatically. Continuous delivery/deployment (CD) would publish or deploy the app; this project does not configure a deployment step. No GitHub secrets are needed for this workflow.

To see actual passing and intentionally failing CI runs, open the [Actions page](https://github.com/123nithya884/virtual-work-internship/actions). A failed-run demonstration and its follow-up fix on a separate branch, plus screenshots of those runs, still need to be added for the internship checklist.
