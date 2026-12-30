# Carregado com source. Define container_engine e user_namespace_options.
# Funciona com Docker ou Podman (force um deles com CONTAINER_ENGINE).
container_engine="${CONTAINER_ENGINE:-$(command -v docker || command -v podman)}"
user_namespace_options=()
if "$container_engine" --version | grep -qi podman; then
    user_namespace_options=(--userns=keep-id)
fi
