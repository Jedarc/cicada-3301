#!/usr/bin/env python3
"""Resolve um código de livro no formato linha:caractere.

Uso: ferramentas/codigo_de_livro.py livro.txt codigo.txt
Linhas do código que não sejam 'número:número' são ignoradas. A contagem começa em 1
e inclui espaços e pontuação.
"""
import pathlib
import re
import sys

from caminhos import caminho_dentro_da_pasta


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    book_lines = pathlib.Path(caminho_dentro_da_pasta(sys.argv[1])).read_text(encoding="utf-8", errors="replace").splitlines()
    code = pathlib.Path(caminho_dentro_da_pasta(sys.argv[2])).read_text(encoding="utf-8", errors="replace")
    message = []
    for line_number, column_number in re.findall(r"^(\d+):(\d+)\s*$", code, re.MULTILINE):
        line_index, column_index = int(line_number) - 1, int(column_number) - 1
        if 0 <= line_index < len(book_lines) and 0 <= column_index < len(book_lines[line_index]):
            message.append(book_lines[line_index][column_index])
        else:
            message.append("?")
    print("".join(message))


if __name__ == "__main__":
    main()
