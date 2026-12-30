#!/usr/bin/env python3
"""Resolve um código de livro no formato capítulo:versículo:caractere.

Uso: ferramentas/codigo_de_livro_versiculo.py livro.txt codigo.txt
O livro tem um versículo por linha: "capítulo:versículo<TAB>texto".
No código, um dígito sozinho na linha entra direto no resultado.
A contagem começa em 1, ignora espaços e inclui pontuação.
"""
import re

from linha_de_comando import read_arguments, read_text

# Ou uma referência (capítulo:versículo, caractere) ou um dígito literal.
REFERENCE_PATTERN = re.compile(r"^(?:([IVX]+:\d+):(\d+)|(\d))[ \t\r]*$", re.MULTILINE)


def character_at(verse: str, position: int) -> str:
    characters = verse.replace(" ", "")
    return characters[position - 1] if 1 <= position <= len(characters) else "?"


def decode(book: str, code: str) -> str:
    verses = dict(line.split("\t", 1) for line in book.splitlines() if "\t" in line)
    return "".join(
        literal or character_at(verses.get(reference, ""), int(position))
        for reference, position, literal in REFERENCE_PATTERN.findall(code)
    )


def main() -> None:
    book_path, code_path = read_arguments(__doc__, 2)
    print(decode(read_text(book_path), read_text(code_path)))


if __name__ == "__main__":
    main()
