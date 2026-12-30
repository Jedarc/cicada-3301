#!/usr/bin/env python3
"""Lê os espaços e tabs de uma mensagem assinada como bits e mostra o texto.

Uso: ferramentas/espacos_para_texto.py mensagem.asc
Espaço vale 0 e tab vale 1. Só o corpo entre o cabeçalho PGP e a assinatura é lido.
"""
import pathlib
import re
import sys


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    message = pathlib.Path(sys.argv[1]).read_bytes().decode("utf-8", errors="replace")
    body = re.search(r"Hash: \w+(.*?)-----BEGIN PGP SIGNATURE", message, re.DOTALL)
    if not body:
        sys.exit("não encontrei uma mensagem PGP assinada no arquivo")
    bits = "".join("0" if character == " " else "1" for character in body[1] if character in " \t")
    print(bytes(int(bits[start:start + 8], 2) for start in range(0, len(bits) - 7, 8)).decode("ascii", errors="replace"))


if __name__ == "__main__":
    main()
