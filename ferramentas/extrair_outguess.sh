#!/usr/bin/env bash
# Extrai a mensagem escondida numa imagem com OutGuess, em container descartável e sem rede.
# Uso: ferramentas/extrair_outguess.sh imagem.jpg  (resultado em saida/imagem.jpg.txt)
set -euo pipefail

[[ "$#" -eq 1 ]] || { echo "uso: $0 imagem.jpg" >&2; exit 2; }
image_path="$(realpath -e "$1")"
tools_directory="$(cd "$(dirname "$0")" && pwd)"
output_directory="$tools_directory/../saida"
mkdir -p "$output_directory"
output_directory="$(realpath "$output_directory")"
output_name="$(basename "$image_path").txt"

# Funciona com Docker ou Podman (force um deles com CONTAINER_ENGINE).
container_engine="${CONTAINER_ENGINE:-$(command -v docker || command -v podman)}"
user_namespace_options=()
if "$container_engine" --version | grep -qi podman; then
    user_namespace_options=(--userns=keep-id)
fi

"$container_engine" build -q -t cicada-outguess "$tools_directory/outguess" >/dev/null
"$container_engine" run --rm "${user_namespace_options[@]}" --network none --read-only --cap-drop ALL --security-opt no-new-privileges \
    --memory 512m --pids-limit 64 --user "$(id -u):$(id -g)" \
    -v "$image_path:/input/image.jpg:ro" -v "$output_directory:/output" \
    cicada-outguess outguess -r /input/image.jpg "/output/$output_name"

echo "Extraído em saida/$output_name"
