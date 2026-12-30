# Debian slim: a interface curses do QEMU precisa de libs que o Alpine divide em vários pacotes.
FROM docker.io/library/debian:trixie-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends qemu-system-x86 qemu-system-gui \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --no-create-home app
USER app
