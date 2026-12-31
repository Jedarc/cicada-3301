#!/usr/bin/env python3
"""Mostra que marca cada tipo de cifra deixaria nas páginas sem solução, sem adivinhar chave.

Uso: python3 ferramentas/descartar_cifras.py [livro.txt]

O livro (em inglês, texto puro, dentro da pasta atual) entra como chave;
sem ele, usa Self-Reliance, de 2014.

desnível:  runas usadas de forma desigual; entre -3 e 3 é o que um sorteio dá.
repetidas: runa igual à anterior; num sorteio, 3,4%.
pares:     blocos de duas runas repetidos; 1,00 é o acaso, cifras de bloco passam muito disso.
período:   sinal da melhor chave repetida de 2 a 200 runas; até 4,5 é acaso.
salt:      coincidência entre linhas que começam com a mesma runa; 3,4% é acaso, 6% é chave igual.
"""
import collections
import hashlib
import itertools
import math
import pathlib
import re
from collections.abc import Iterator

import runas
from linha_de_comando import read_arguments, read_text

ARTIFACTS = pathlib.Path(__file__).resolve().parent.parent / "artefatos"
MESSAGE_BOOK = ARTIFACTS / "2013/livro-do-codigo.txt"
KEY_BOOK = ARTIFACTS / "2014/self-reliance.txt"
UNSOLVED_SECTIONS = slice(7, 16)
SIZE = len(runas.RUNES)
CHANCE = 1 / SIZE
LONGEST_PERIOD = 200


def unsolved_lines() -> list[list[int]]:
    text = "/".join(runas.load_sections()[UNSOLVED_SECTIONS])
    lines = ([runas.RUNES.index(rune) for rune in runas.runes_in(line)] for line in re.split("[/%]", text))
    return [line for line in lines if line]


def artifact_text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def text_values(text: str) -> list[int]:
    words = re.findall("[A-Z]+", text.upper())
    return [value for word in words for value in runas.key_values(word)]


def scattered_runes() -> Iterator[int]:
    """Runas com cara de sorteio, mas iguais a cada execução."""
    for counter in itertools.count():
        digest = hashlib.sha256(str(counter).encode()).digest()
        yield int.from_bytes(digest, "big") % SIZE


def add_key(message: list[int], key: list[int]) -> list[int]:
    return [(value + key[index % len(key)]) % SIZE for index, value in enumerate(message)]


def cipher_in_pairs(message: list[int]) -> list[int]:
    """Cifra de Hill 2x2: cada par de runas vira outro par."""
    pairs = zip(message[::2], message[1::2])
    return [value for first, second in pairs for value in ((3 * first + 7 * second) % SIZE, (5 * first + 2 * second) % SIZE)]


def add_salted_key(message: list[int], line_sizes: list[int], scattered: Iterator[int]) -> list[int]:
    """A primeira runa de cada linha é o salt, que escolhe a chave da linha."""
    keys = [list(itertools.islice(scattered, max(line_sizes))) for _ in range(SIZE)]
    output: list[int] = []
    for size in line_sizes:
        salt = next(scattered)
        output += [salt, *add_key(message[len(output) + 1:len(output) + size], keys[salt])]
    return output


def unevenness(values: list[int]) -> float:
    counts = collections.Counter(values)
    expected = len(values) / SIZE
    chi_square = sum((counts[rune] - expected) ** 2 / expected for rune in range(SIZE))
    return (chi_square - (SIZE - 1)) / math.sqrt(2 * (SIZE - 1))


def repeated_rate(values: list[int]) -> float:
    return sum(first == second for first, second in zip(values, values[1:])) / (len(values) - 1)


def equal_pairs(items: list) -> tuple[int, int]:
    """Quantos pares de itens são iguais e quantos pares existem."""
    equal = sum(math.comb(count, 2) for count in collections.Counter(items).values())
    return equal, math.comb(len(items), 2)


def repeated_blocks(values: list[int]) -> float:
    equal, total = equal_pairs(list(zip(values[::2], values[1::2])))
    return equal / total * SIZE ** 2


def coincidence(columns: list[list[int]]) -> tuple[float, float]:
    """Taxa de runas iguais dentro das colunas e quantos desvios ela fica acima do acaso."""
    counts = [equal_pairs(column) for column in columns]
    equal, total = (sum(values) for values in zip(*counts))
    return equal / total, (equal - total * CHANCE) / math.sqrt(total * CHANCE * (1 - CHANCE))


def strongest_period(values: list[int]) -> float:
    return max(coincidence([values[start::period] for start in range(period)])[1] for period in range(2, LONGEST_PERIOD + 1))


def same_salt_rate(values: list[int], line_sizes: list[int]) -> float:
    columns = collections.defaultdict(list)
    start = 0
    for size in line_sizes:
        salt, *rest = values[start:start + size]
        for position, value in enumerate(rest):
            columns[salt, position].append(value)
        start += size
    return coincidence(list(columns.values()))[0]


def main() -> None:
    arguments = read_arguments(__doc__, 0, 1)
    key_text = read_text(arguments[0]) if arguments else artifact_text(KEY_BOOK)
    lines = unsolved_lines()
    line_sizes = [len(line) for line in lines]
    unsolved = [value for line in lines for value in line]
    message = text_values(artifact_text(MESSAGE_BOOK))[:len(unsolved)]
    scattered = scattered_runes()
    samples = {
        "PÁGINAS SEM SOLUÇÃO": unsolved,
        "runas sorteadas": list(itertools.islice(scattered, len(unsolved))),
        "palavra-chave": add_key(message, runas.key_values("DIVINITY")),
        "livro como chave": add_key(message, text_values(key_text)),
        "o próprio texto como chave": add_key(message, runas.key_values("DIVINITY") + message),
        "runas cifradas em pares": cipher_in_pairs(message),
        "salt no começo da linha": add_salted_key(message, line_sizes, scattered),
    }
    print(f"{'':27} desnível  repetidas  pares  período   salt")
    for name, values in samples.items():
        print(f"{name:27} {unevenness(values):8.1f}  {repeated_rate(values):9.2%}  {repeated_blocks(values):5.2f}"
              f"  {strongest_period(values):7.1f}  {same_salt_rate(values, line_sizes):5.2%}")


if __name__ == "__main__":
    main()
