#!/usr/bin/env python3
"""Lê os espaços e tabs de uma mensagem assinada como bits e mostra o texto.

Uso: ferramentas/espacos_para_texto.py mensagem.asc
Espaço vale 0 e tab vale 1. Só o corpo entre o cabeçalho PGP e a assinatura é lido.
"""
import sys

from linha_de_comando import read_arguments, read_text

BITS = {" ": "0", "\t": "1"}


def signed_body(message: str) -> str:
    _, found_header, after_header = message.partition("Hash: ")
    body, found_signature, _ = after_header.partition("-----BEGIN PGP SIGNATURE")
    if not found_header or not found_signature:
        sys.exit("não encontrei uma mensagem PGP assinada no arquivo")
    return body.partition("\n")[2]  # descarta o resto da linha "Hash: ..."


def decode_whitespace(text: str) -> str:
    bits = "".join(BITS[character] for character in text if character in BITS)
    octets = (bits[start:start + 8] for start in range(0, len(bits) - 7, 8))
    return bytes(int(octet, 2) for octet in octets).decode("ascii", errors="replace")


def main() -> None:
    message_path, = read_arguments(__doc__, 1)
    print(decode_whitespace(signed_body(read_text(message_path))))


if __name__ == "__main__":
    main()
