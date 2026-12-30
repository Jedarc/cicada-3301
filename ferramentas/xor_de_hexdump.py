#!/usr/bin/env python3
"""Monta os bytes de um hexdump ("deslocamento: bytes") e faz XOR com outro arquivo.

Uso: ferramentas/xor_de_hexdump.py hexdump.txt arquivo_chave saida
As linhas fora do formato são ignoradas. O deslocamento é lido em hexadecimal.
"""
import pathlib
import re
import sys

from linha_de_comando import path_inside_current_directory, read_arguments, read_text

CHUNK_PATTERN = re.compile(r"^[ \t]*([0-9a-f]{7}):[ \t]*((?:[0-9a-f]{2})+)", re.MULTILINE)


def parse_chunks(hexdump: str) -> dict[int, bytes]:
    return {int(offset, 16): bytes.fromhex(hexadecimal) for offset, hexadecimal in CHUNK_PATTERN.findall(hexdump)}


def join_chunks(chunks: dict[int, bytes]) -> bytes:
    data = bytearray()
    for offset in sorted(chunks):
        if offset != len(data):
            sys.exit(f"lacuna ou sobreposição no deslocamento {offset:#x}")
        data += chunks[offset]
    return bytes(data)


def main() -> None:
    hexdump_argument, key_argument, output_argument = read_arguments(__doc__, 3)
    chunks = parse_chunks(read_text(hexdump_argument))
    data = join_chunks(chunks)
    key = pathlib.Path(path_inside_current_directory(key_argument)).read_bytes()
    output_path = pathlib.Path(path_inside_current_directory(output_argument))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(bytes(byte ^ key_byte for byte, key_byte in zip(data, key)))
    print(f"{len(chunks)} trechos, {len(data)} bytes gravados em {output_path}")


if __name__ == "__main__":
    main()
