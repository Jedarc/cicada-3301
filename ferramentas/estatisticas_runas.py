#!/usr/bin/env python3
"""Mede cada trecho do Liber Primus para comparar os resolvidos com os não resolvidos.

Uso: python3 ferramentas/estatisticas_runas.py

coincidência: perto de 1,00 as runas parecem sorteadas; texto em inglês fica bem acima.
repetidas:    quantas vezes uma runa vem duas vezes seguidas; num sorteio seriam 3,4%.
"""
import collections

import runas


def index_of_coincidence(values: str) -> float:
    pairs = sum(count * (count - 1) for count in collections.Counter(values).values())
    return len(runas.RUNES) * pairs / (len(values) * (len(values) - 1))


def repeated_rate(values: str) -> float:
    return sum(first == second for first, second in zip(values, values[1:])) / (len(values) - 1)


def main() -> None:
    print("trecho  runas  coincidência  repetidas")
    for number, section in enumerate(runas.load_sections()):
        runes = runas.runes_in(section)
        print(f"{number:6}  {len(runes):5}  {index_of_coincidence(runes):12.2f}  {repeated_rate(runes):9.1%}")


if __name__ == "__main__":
    main()
