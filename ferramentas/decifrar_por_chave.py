#!/usr/bin/env python3
"""Subtrai uma chave numérica, letra a letra, de um texto.

Uso: ferramentas/decifrar_por_chave.py arquivo '3,1,4,1,5'
A chave reinicia a cada linha e se repete quando a linha é mais longa que ela.
Espaços e pontuação não consomem posições da chave.
"""
import pathlib
import string
import sys

from caminhos import caminho_dentro_da_pasta


def decipher_line(line: str, key: list[int]) -> str:
    result = []
    letter_position = 0
    for character in line:
        for alphabet in (string.ascii_lowercase, string.ascii_uppercase):
            if character in alphabet:
                shift = key[letter_position % len(key)]
                character = alphabet[(alphabet.index(character) - shift) % 26]
                letter_position += 1
                break
        result.append(character)
    return "".join(result)


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    key = [int(value) for value in sys.argv[2].split(",")]
    for line in pathlib.Path(caminho_dentro_da_pasta(sys.argv[1])).read_text(encoding="utf-8", errors="replace").splitlines():
        print(decipher_line(line, key))


if __name__ == "__main__":
    main()
