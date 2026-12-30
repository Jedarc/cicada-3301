#!/usr/bin/env python3
"""Resolve um código de livro no formato parágrafo:sentença:palavra:letra.

Uso: ferramentas/codigo_de_livro_paragrafo.py livro.txt codigo.txt
O livro tem um parágrafo por linha. No código, um caractere sozinho na linha
entra direto no resultado. A contagem começa em 1.
"""
import re

from linha_de_comando import read_arguments, read_text

# Ou uma referência de quatro números ou um caractere literal.
REFERENCE_PATTERN = re.compile(r"^(?:(\d+):(\d+):(\d+):(\d+)|([a-z0-9.]))[ \t\r]*$", re.MULTILINE)
SENTENCE_BREAK = re.compile(r"(?<=[.!?])[”\"’]?\s+")
WORD_PATTERN = re.compile(r"[A-Za-z’'\-]+")


def character_at(paragraphs: list[str], paragraph: int, sentence: int, word: int, letter: int) -> str:
    try:
        words = WORD_PATTERN.findall(SENTENCE_BREAK.split(paragraphs[paragraph - 1])[sentence - 1])
        return words[word - 1][letter - 1].lower()
    except IndexError:
        return "?"


def decode(book: str, code: str) -> str:
    paragraphs = book.splitlines()
    return "".join(
        literal or character_at(paragraphs, *map(int, numbers))
        for *numbers, literal in REFERENCE_PATTERN.findall(code)
    )


def main() -> None:
    book_path, code_path = read_arguments(__doc__, 2)
    print(decode(read_text(book_path), read_text(code_path)))


if __name__ == "__main__":
    main()
