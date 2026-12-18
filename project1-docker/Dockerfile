# --- Stage 1: Builder ---
FROM python:3.11-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- Stage 2: Final Production Image ---
FROM python:3.11-slim
WORKDIR /app

# Create a non-root user for better container security
RUN useradd --create-home appuser

# Copy only the installed packages from Stage 1
COPY --from=builder /install /usr/local
COPY app.py .

USER appuser
EXPOSE 5000

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
