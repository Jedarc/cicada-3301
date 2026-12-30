# Debian trixie porque o outguess não existe em Alpine nem em imagens chiseled.
FROM docker.io/library/debian:trixie-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends outguess \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --no-create-home app
USER app
