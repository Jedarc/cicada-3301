#!/usr/bin/env python3
"""Lê os espaços e tabs de uma mensagem assinada como bits e mostra o texto.

Uso: ferramentas/espacos_para_texto.py mensagem.asc
Espaço vale 0 e tab vale 1. Só o corpo entre o cabeçalho PGP e a assinatura é lido.
"""
from linha_de_comando import read_arguments, read_text
from mensagem_assinada import signed_body

BITS = {" ": "0", "\t": "1"}


def decode_whitespace(text: str) -> str:
    bits = "".join(BITS[character] for character in text if character in BITS)
    octets = (bits[start:start + 8] for start in range(0, len(bits) - 7, 8))
    return bytes(int(octet, 2) for octet in octets).decode("ascii", errors="replace")


def main() -> None:
    message_path, = read_arguments(__doc__, 1)
    print(decode_whitespace(signed_body(read_text(message_path))))


if __name__ == "__main__":
    main()
