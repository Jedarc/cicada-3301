#!/usr/bin/env bash
# Baixa os acervos da comunidade em commits fixos para acervos/ (cerca de 2 GB). Nada é executado.
set -euo pipefail

root_directory="$(cd "$(dirname "$0")/.." && pwd)"
archives_directory="$root_directory/acervos"
export GIT_LFS_SKIP_SMUDGE=1

fetch_archive() {
    local name="$1" url="$2" commit="$3"
    shift 3
    local target="$archives_directory/$name"
    if [[ -d "$target" ]]; then
        echo "== $name: já existe, mantido"
        return
    fi
    echo "== $name"
    git init -q "$target"
    git -C "$target" config core.symlinks false
    git -C "$target" config core.hooksPath /dev/null
    git -C "$target" remote add origin "$url"
    if [[ "$#" -gt 0 ]]; then
        git -C "$target" sparse-checkout set --cone "$@"
    fi
    git -C "$target" fetch -q --depth 1 --filter=blob:none origin "$commit"
    git -C "$target" checkout -q FETCH_HEAD
    find "$target" -type f ! -path '*/.git/*' -perm /111 -exec chmod a-x {} +
}

mkdir -p "$archives_directory"
fetch_archive cicada-solvers https://github.com/cicada-solvers/The-Complete-Cicada3301-Archive.git \
    8300e9a242257934c91fcc4fc315b70632c25e01
fetch_archive rtkd-iddqd https://github.com/rtkd/iddqd.git \
    f2267b0c2f1e1d2662806b90b9c3a2953b3a7023
fetch_archive krisyotam https://github.com/krisyotam/cicada3301.git \
    ccb069b25cce2cf1aa590ce9bdc88a51715c6a0d \
    puzzles liber-primus pgp timeline community media/audio

echo "Conferindo integridade..."
cd "$root_directory" && sha256sum --check --quiet acervos.sha256 && echo "Tudo confere."
