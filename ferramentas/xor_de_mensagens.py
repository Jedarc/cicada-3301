#!/usr/bin/env python3
"""Faz XOR entre os blocos hexadecimais de várias mensagens assinadas.

Uso: ferramentas/xor_de_mensagens.py primeira.txt segunda.txt terceira.txt saida.txt
"""
import functools
import pathlib

from linha_de_comando import path_inside_current_directory, read_arguments, read_text
from mensagem_assinada import signed_body


def xor(data: bytes, key: bytes) -> bytes:
    return bytes(byte ^ key_byte for byte, key_byte in zip(data, key, strict=True))


def main() -> None:
    *message_paths, output_argument = read_arguments(__doc__, 4)
    blocks = [bytes.fromhex("".join(signed_body(read_text(path)).split())) for path in message_paths]
    output_path = pathlib.Path(path_inside_current_directory(output_argument))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(functools.reduce(xor, blocks))
    print(f"resultado gravado em {output_path}")


if __name__ == "__main__":
    main()
