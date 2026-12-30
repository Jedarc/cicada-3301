#!/usr/bin/env bash
# Dá boot na ISO de 2013 em QEMU dentro de um container sem rede, sem disco e sem privilégios.
set -euo pipefail

root_directory="$(cd "$(dirname "$0")/.." && pwd)"
iso_path="$root_directory/saida/3301.iso"
expected_hash=784643558799dd8bb3e172f31df6d6ca2f397fd61cb8fc371bf930f1e5ae6b7f

mkdir -p "$root_directory/saida"
cat "$root_directory"/artefatos/2013/3301.iso.parte-* > "$iso_path"
echo "$expected_hash  $iso_path" | sha256sum --check --quiet

# Funciona com Docker ou Podman (force um deles com CONTAINER_ENGINE).
container_engine="${CONTAINER_ENGINE:-$(command -v docker || command -v podman)}"
user_namespace_options=()
if "$container_engine" --version | grep -qi podman; then
    user_namespace_options=(--userns=keep-id)
fi

"$container_engine" build -q -t cicada-qemu "$root_directory/ferramentas/qemu" >/dev/null
"$container_engine" run -it --rm "${user_namespace_options[@]}" --network none --read-only \
    --cap-drop ALL --security-opt no-new-privileges --user "$(id -u):$(id -g)" \
    -e TERM=xterm-256color -v "$iso_path:/input/3301.iso:ro" \
    cicada-qemu qemu-system-i386 -m 256 -nic none -boot d -cdrom /input/3301.iso \
    -display curses -no-reboot
