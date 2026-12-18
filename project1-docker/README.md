# Project 1: Containerized Flask + PostgreSQL App with Jenkins CI/CD

A multi-container Python Flask web application connected to PostgreSQL, orchestrated with Docker Compose and automated via Jenkins CI/CD to build and push images to Docker Hub.

---

## Case Study 2: Container Security & Image Size Reduction via Multi-Stage Builds

### 1. Problem
A standard single-stage `Dockerfile` bundles build-time tools, pip caches, and unnecessary OS packages into the final production image. This creates three issues:
- **Bloated image size:** Slower CI/CD builds, heavier Docker Hub pushes, and slower container startups.
- **Expanded attack surface:** Extra binaries and package caches increase exposure to known vulnerabilities.
- **Root privileges by default:** Containers run as `root` unless explicitly configured otherwise, increasing risk if an application vulnerability is exploited.

### 2. Solution Implemented
1. **Multi-Stage Docker Build:**
   - **Stage 1 (`builder`):** Installs all Python dependencies (`flask`, `psycopg2-binary`, `gunicorn`) into an isolated `/install` directory using `pip install --no-cache-dir --prefix=/install`.
   - **Stage 2 (final image):** Starts from a clean `python:3.11-slim` base image and copies **only** `/install` and `app.py` from Stage 1—leaving behind build artifacts and pip caches.
2. **Non-Root Runtime User:**
   - Created a dedicated `appuser` (`useradd --create-home appuser`) and switched to `USER appuser` before launching `gunicorn`, enforcing least-privilege execution.
3. **Production WSGI Server:**
   - Replaced Flask's development server with `gunicorn` for more reliable production request handling.
4. **Secure CI/CD Credentials:**
   - Used Jenkins `withCredentials` with `--password-stdin` to authenticate to Docker Hub without hardcoding secrets, and ran `docker logout` in the `post { always { ... } }` block.

### 3. Impact & Takeaways
- **Smaller, cleaner image:** Separates build-time dependencies from the runtime image, typically cutting image size significantly compared to single-stage full base images (check your exact local size with `docker images flask-db-app:v1`).
- **Improved security posture:** Non-root execution and minimal runtime contents reduce the potential blast radius if the web app is compromised.
- **Consistent deployments:** Docker Compose orchestrates both `web` and `db` over an isolated bridge network with persistent storage (`pgdata` volume), while Jenkins automates versioning using `BUILD_NUMBER`.

---

## Quick Start
```bash
# Start Flask app + PostgreSQL
docker compose up -d --build

# Verify endpoints
curl http://localhost:5001/
curl http://localhost:5001/db

# Stop stack (preserves pgdata volume)
docker compose down
