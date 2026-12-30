#!/usr/bin/env python3
"""Resolve um código de livro no formato linha:caractere.

Uso: ferramentas/codigo_de_livro.py livro.txt codigo.txt
Linhas do código que não sejam 'número:número' são ignoradas. A contagem começa em 1
e inclui espaços e pontuação.
"""
import pathlib
import re
import sys


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    book_lines = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace").splitlines()  # NOSONAR: ler o arquivo que o usuário indica é o propósito
    code = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace")  # NOSONAR: ler o arquivo que o usuário indica é o propósito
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
