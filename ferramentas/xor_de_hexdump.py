#!/usr/bin/env python3
"""Monta os bytes de um hexdump ("deslocamento: bytes") e faz XOR com outro arquivo.

Uso: ferramentas/xor_de_hexdump.py hexdump.txt arquivo_chave saida
As linhas fora do formato são ignoradas. O deslocamento é lido em hexadecimal.
"""
import pathlib
import re
import sys

from caminhos import caminho_dentro_da_pasta


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    hexdump_path, key_path, output_path = (
        pathlib.Path(caminho_dentro_da_pasta(argument)) for argument in sys.argv[1:])
    chunks = {}
    for offset, hexadecimal in re.findall(
            r"^[ \t]*([0-9a-f]{7}):[ \t]*((?:[0-9a-f]{2})+)", hexdump_path.read_text(), re.MULTILINE):
        chunks[int(offset, 16)] = bytes.fromhex(hexadecimal)
    data = bytearray()
    for offset in sorted(chunks):
        if offset != len(data):
            sys.exit(f"lacuna ou sobreposição no deslocamento {offset:#x}")
        data += chunks[offset]
    key = key_path.read_bytes()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(bytes(byte ^ key_byte for byte, key_byte in zip(data, key)))
    print(f"{len(chunks)} trechos, {len(data)} bytes gravados em {output_path}")


if __name__ == "__main__":
    main()
