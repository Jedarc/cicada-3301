#!/usr/bin/env python3
"""Desfaz uma transposição: escreve o texto em linhas e lê as colunas na ordem dada.

Uso: ferramentas/reordenar_colunas.py 'texto cifrado' '1,7,3,6,2,5,4'
A largura da linha é a quantidade de números da ordem. Espaços são ignorados.
"""
from linha_de_comando import read_arguments


def reorder_columns(text: str, order: list[int]) -> str:
    compact_text = "".join(text.split())
    rows = (compact_text[start:start + len(order)] for start in range(0, len(compact_text), len(order)))
    return "".join(row[column - 1] for row in rows for column in order if column <= len(row))


def main() -> None:
    text, order_argument = read_arguments(__doc__, 2)
    print(reorder_columns(text, [int(column) for column in order_argument.split(",")]))


if __name__ == "__main__":
    main()
