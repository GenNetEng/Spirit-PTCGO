# SpiritPTCGO server image. Server logic only: card art is NEVER baked in.
# Mount it at runtime at /srv/spirit/spirit/assets/cards (see compose.yaml).

# ---- stage 1: build Python deps (UnityPy has no aarch64 wheel; needs a compiler) ----
FROM python:3.12-slim AS deps
RUN apt-get update \
 && apt-get install -y --no-install-recommends g++ gcc libc6-dev \
 && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /requirements.txt
RUN python -m venv /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir -r /requirements.txt

# ---- stage 2: runtime (no compiler) ----
FROM python:3.12-slim
RUN useradd --create-home --shell /usr/sbin/nologin spirit \
 && mkdir -p /srv/spirit-state /srv/spirit-cache /srv/spirit/spirit/assets/cards \
 && chown spirit:spirit /srv/spirit /srv/spirit-state /srv/spirit-cache
COPY --from=deps /opt/venv /opt/venv
COPY --chown=spirit:spirit . /srv/spirit
COPY --chmod=0755 docker/entrypoint.sh /entrypoint.sh
USER spirit
WORKDIR /srv/spirit
ENV PATH=/opt/venv/bin:$PATH \
    PYTHONPATH=/srv/spirit \
    PYTHONUNBUFFERED=1 \
    SPIRIT_BUNDLE_DISK_CACHE_DIR=/srv/spirit-cache \
    SPIRIT_ENDPOINT_FROM_DIALED_ADDR=0
EXPOSE 8000 39389
ENTRYPOINT ["/entrypoint.sh"]
