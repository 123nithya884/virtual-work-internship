# Campus Events — Docker and CI Internship Task

A campus event experience with a responsive three-page static website, alongside a Flask college-event portal packaged with Docker Compose and PostgreSQL. The service exposes `/health`, which returns `ok`.`r`n`r`n## Live website`r`n`r`nhttps://123nithya884.github.io/virtual-work-internship/`r`n`r`nThe static pages (`index.html`, `events.html`, and `about.html`) are hosted on GitHub Pages over HTTPS. Pages serves the HTML, CSS, and JavaScript files through a CDN. A push to the publishing branch triggers a new deployment; allow a short time for it to appear. `404.html` is the custom not-found page.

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
- `.github/workflows/ci.yml` — tests and builds the Docker image on pushes and pull requests to `main`.`r`n- `index.html`, `events.html`, `about.html`, `styles.css`, `site.js`, and `404.html` — the responsive static website and custom not-found page.

## Run locally

Requirements: Docker Desktop with Docker Compose.

1. Copy `.env.example` to `.env` and change the sample `DB_PASSWORD` to a local password.
2. Start the app and database: `docker compose up --build -d`
3. Open <http://localhost:8080> and add an event.
4. Check health: `curl http://localhost:8080/health` — it should return `ok`.
5. View containers: `docker ps`.
6. Stop containers while keeping database data: `docker compose down`. Events persist in the `postgres_data` volume. `docker compose down -v` also removes the database volume.

## Continuous integration

The GitHub Actions workflow checks out the code, sets up Python 3.12, installs dependencies, runs three automated tests, and builds the Docker image. GitHub Pages publishes the static website from the `main` branch root. CI checks changes automatically; Pages handles website deployment. No repository secrets are needed.

## CI failure and fix demonstration

On the separate `ci-demo` branch, [PR #1](https://github.com/123nithya884/virtual-work-internship/pull/1) first changed the event assertion to an incorrect expectation. GitHub Actions recorded the [failed run](https://github.com/123nithya884/virtual-work-internship/actions/runs/49600367772). The assertion was then corrected, and the [follow-up run passed](https://github.com/123nithya884/virtual-work-internship/actions/runs/49600579481). The demonstration PR is not merged; `main` remains green. Open each run link to view its check details and logs.

## Local runtime evidence

Add a screenshot of the running portal and the actual `docker ps` output after running it locally. Docker is not installed in the environment used to prepare this repository, so genuine local runtime evidence could not be captured here.

## Configuration and safety

The database password is read from `DB_PASSWORD`. `.env` is ignored by Git and must not be committed. `.env.example` contains only a replaceable sample value.

