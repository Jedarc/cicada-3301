#!/usr/bin/env python3
"""Resolve um código de livro no formato capítulo:versículo:caractere.

Uso: ferramentas/codigo_de_livro_versiculo.py livro.txt codigo.txt
O livro tem um versículo por linha: "capítulo:versículo<TAB>texto".
No código, um dígito sozinho na linha entra direto no resultado.
A contagem começa em 1, ignora espaços e inclui pontuação.
"""
import pathlib
import re
import sys

from caminhos import caminho_dentro_da_pasta


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    book_lines = pathlib.Path(caminho_dentro_da_pasta(sys.argv[1])).read_text(encoding="utf-8").splitlines()
    verses = dict(line.split("\t", 1) for line in book_lines if "\t" in line)
    code = pathlib.Path(caminho_dentro_da_pasta(sys.argv[2])).read_text(encoding="utf-8", errors="replace")
    message = []
    for chapter, verse, position, literal in re.findall(
            r"^(?:([IVX]+):(\d+):(\d+)|(\d))[ \t\r]*$", code, re.MULTILINE):
        if literal:
            message.append(literal)
            continue
        characters = verses.get(f"{chapter}:{verse}", "").replace(" ", "")
        index = int(position) - 1
        message.append(characters[index] if 0 <= index < len(characters) else "?")
    print("".join(message))


if __name__ == "__main__":
    main()
