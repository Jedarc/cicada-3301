#!/usr/bin/env python3
"""Resolve um código de livro no formato linha:caractere.

Uso: ferramentas/codigo_de_livro.py livro.txt codigo.txt
Linhas do código que não sejam 'número:número' são ignoradas. A contagem começa em 1
e inclui espaços e pontuação.
"""
import re

from linha_de_comando import read_arguments, read_text

REFERENCE_PATTERN = re.compile(r"^(\d+):(\d+)\s*$", re.MULTILINE)


def character_at(book_lines: list[str], line_number: int, column_number: int) -> str:
    if 1 <= line_number <= len(book_lines) and 1 <= column_number <= len(book_lines[line_number - 1]):
        return book_lines[line_number - 1][column_number - 1]
    return "?"


def decode(book: str, code: str) -> str:
    book_lines = book.splitlines()
    return "".join(
        character_at(book_lines, int(line_number), int(column_number))
        for line_number, column_number in REFERENCE_PATTERN.findall(code)
    )


def main() -> None:
    book_path, code_path = read_arguments(__doc__, 2)
    print(decode(read_text(book_path), read_text(code_path)))


if __name__ == "__main__":
    main()
