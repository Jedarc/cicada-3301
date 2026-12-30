#!/usr/bin/env python3
"""Monta as três imagens escondidas no hexadecimal do onion de 2014.

Uso: ferramentas/separar_imagens.py pagina.html prefixo_de_saida
Ignora a primeira linha (o comentário HTML), inverte todos os bits e separa os JPEGs.
O terceiro está de trás para a frente e é desvirado.
"""
import pathlib
import sys

from linha_de_comando import path_inside_current_directory, read_arguments, read_text

# Um JPEG começa com FF D8 e termina com FF D9; invertido, fica ao contrário.
END_THEN_START = b"\xff\xd9\xff\xd8"
END_THEN_REVERSED_END = b"\xff\xd9\xd9\xff"


def split_images(data: bytes) -> list[bytes]:
    first_boundary = data.find(END_THEN_START)
    second_boundary = data.rfind(END_THEN_REVERSED_END)
    if first_boundary < 0 or second_boundary < 0:
        sys.exit("não encontrei as três imagens nos dados")
    first_end, second_end = first_boundary + 2, second_boundary + 2
    return [data[:first_end], data[first_end:second_end], data[second_end:][::-1]]


def main() -> None:
    page_path, output_prefix = read_arguments(__doc__, 2)
    hexadecimal = "".join(read_text(page_path).partition("\n")[2].split())
    data = bytes(byte ^ 0xFF for byte in bytes.fromhex(hexadecimal))
    for number, image in enumerate(split_images(data), start=1):
        output_path = pathlib.Path(path_inside_current_directory(f"{output_prefix}-{number}.jpg"))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(image)
        print(f"{output_path.name}: {len(image)} bytes")


if __name__ == "__main__":
    main()
