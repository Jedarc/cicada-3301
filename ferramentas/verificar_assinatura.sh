#!/usr/bin/env bash
# Confere a assinatura do 3301 num chaveiro temporário e mostra SOMENTE o texto assinado.
# Uso: ferramentas/verificar_assinatura.sh mensagem.txt
set -euo pipefail

[ "$#" -eq 1 ] || { echo "uso: $0 mensagem.txt" >&2; exit 2; }
fingerprint=6D854CD7933322A601C3286D181F01E57A35090F
public_key="$(dirname "$0")/../acervos/krisyotam/pgp/key/cicada-3301-public-key.asc"

GNUPGHOME="$(mktemp -d)"
export GNUPGHOME
trap 'gpgconf --kill all; rm -rf "$GNUPGHOME"' EXIT

gpg --batch --quiet --import "$public_key"
if gpg --batch --quiet --status-file "$GNUPGHOME/status" --output "$GNUPGHOME/signed.txt" \
        --decrypt -- "$1" 2>/dev/null \
    && grep -q "^\[GNUPG:\] VALIDSIG $fingerprint " "$GNUPGHOME/status"; then
    echo "VÁLIDA: assinada pela chave 7A35090F. Só o texto abaixo está autenticado:"
    echo "-----"
    cat -v "$GNUPGHOME/signed.txt"
else
    echo "NÃO VERIFICADA: não atribua esta mensagem ao 3301"
    exit 1
fi
