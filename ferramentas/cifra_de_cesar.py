#!/usr/bin/env python3
"""Aplica um deslocamento de César. Sem deslocamento informado, lista todos.

Uso: ferramentas/cifra_de_cesar.py 'texto cifrado' [deslocamento]
Só letras são alteradas; o deslocamento positivo avança no alfabeto.
"""
import string
import sys


def shift_text(text: str, shift: int) -> str:
    result = []
    for character in text:
        for alphabet in (string.ascii_lowercase, string.ascii_uppercase):
            if character in alphabet:
                character = alphabet[(alphabet.index(character) + shift) % 26]
                break
        result.append(character)
    return "".join(result)


def main() -> None:
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    text = sys.argv[1]
    if len(sys.argv) == 3:
        print(shift_text(text, int(sys.argv[2])))
        return
    for shift in range(26):
        print(f"{shift:2d}  {shift_text(text, shift)}")


if __name__ == "__main__":
    main()
