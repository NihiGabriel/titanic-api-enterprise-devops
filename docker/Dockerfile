# Stage 1: Build
FROM python:3.11-slim AS builder
WORKDIR /app
RUN apt-get update && apt-get install -y gcc libpq-dev
# We point to ../app/ because the Dockerfile is inside /docker
# FIX: Explicitly upgrade pip and core build tools to bypass CVEs
RUN pip install --no-cache-dir --upgrade pip setuptools wheel
COPY app/requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Runtime
FROM python:3.11-slim
RUN apt-get update && apt-get install -y libpq-dev curl && rm -rf /var/lib/apt/lists/*
RUN useradd -m appuser
USER appuser
WORKDIR /home/appuser/app
# Copy installed packages from builder
COPY --from=builder /root/.local /home/appuser/.local
# Copy the app code from the root's app folder
COPY --chown=appuser:appuser app/ . 

ENV PATH=/home/appuser/.local/bin:$PATH
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:8000/health || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]
