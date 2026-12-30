# The website and the server in one container.
#
#   docker compose up app            then open http://127.0.0.1:8000
#   docker run --rm -p 127.0.0.1:8000:8000 $(docker build -q .)
#
# The server has no login. On its own the container is read-only; docker-compose.yml lets you register objects, but only from your computer.
FROM node:22-slim AS site
WORKDIR /src/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY frontend ./
# Everything in the finished website can be read by its visitors, a map token too. So give it only a token that is limited to your address.
ARG VITE_CESIUM_ION_TOKEN=
RUN VITE_BACKEND_URL=same npm run build

FROM python:3.12-slim
# libexpat1: needed by rasterio, and missing in the slim image
RUN apt-get update && apt-get install -y --no-install-recommends libexpat1 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY LICENSE NOTICE ./
COPY backend/ulpin3d backend/ulpin3d
COPY backend/data backend/data
COPY backend/examples backend/examples
COPY ml/models ml/models
COPY ml/results ml/results
COPY --from=site /src/frontend/dist site
RUN useradd --create-home ulpin && mkdir /data && chown ulpin /data
USER ulpin
VOLUME /data
ENV PYTHONPATH=/app/backend PYTHONUNBUFFERED=1 ULPIN_SITE=/app/site ULPIN_READ_ONLY=1 \
    REGISTRY_DB_PATH=/data/registry.db RRR_DB_PATH=/data/rrr.db ULPIN_RUNS_DIR=/data/runs
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=4)"]
CMD ["python", "-m", "ulpin3d.cli", "serve", "--host", "0.0.0.0"]
