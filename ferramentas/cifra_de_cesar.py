#!/usr/bin/env python3
"""Aplica um deslocamento de César. Sem deslocamento informado, lista todos.

Uso: ferramentas/cifra_de_cesar.py 'texto cifrado' [deslocamento]
Só letras são alteradas; o deslocamento positivo avança no alfabeto.
"""
from alfabeto import shift_letter
from linha_de_comando import read_arguments


def shift_text(text: str, shift: int) -> str:
    return "".join(shift_letter(character, shift) for character in text)


def main() -> None:
    text, *requested_shift = read_arguments(__doc__, 1, 2)
    if requested_shift:
        print(shift_text(text, int(requested_shift[0])))
        return
    for shift in range(26):
        print(f"{shift:2d}  {shift_text(text, shift)}")


if __name__ == "__main__":
    main()
