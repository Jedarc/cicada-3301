#!/usr/bin/env python3
"""Subtrai uma chave numérica, letra a letra, de um texto.

Uso: ferramentas/decifrar_por_chave.py arquivo '3,1,4,1,5'
A chave reinicia a cada linha e se repete quando a linha é mais longa que ela.
Espaços e pontuação não consomem posições da chave.
"""
import itertools
import string

from alfabeto import shift_letter
from linha_de_comando import read_arguments, read_text


def decipher_line(line: str, key: list[int]) -> str:
    key_stream = itertools.cycle(key)
    return "".join(
        shift_letter(character, -next(key_stream)) if character in string.ascii_letters else character
        for character in line
    )


def main() -> None:
    path_argument, key_argument = read_arguments(__doc__, 2)
    key = [int(value) for value in key_argument.split(",")]
    for line in read_text(path_argument).splitlines():
        print(decipher_line(line, key))


if __name__ == "__main__":
    main()
