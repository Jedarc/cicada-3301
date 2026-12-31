#!/usr/bin/env python3
"""Soma os primos das runas em cada frase, para conferir uma solução do Liber Primus.

Uso: python3 ferramentas/somar_frases.py solucao.txt

O arquivo traz o texto em inglês, com ponto ou quebra de linha no fim de cada frase.
"""
import re

import runas
from linha_de_comando import read_arguments, read_text

RUNE_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101,
               103, 107, 109]
SHORT_SENTENCE_WORDS = 7


def is_prime(number: int) -> bool:
    return number > 1 and all(number % divisor for divisor in range(2, int(number**0.5) + 1))


def sentences_in(text: str) -> list[list[str]]:
    without_apostrophes = re.sub(r"['’]", "", text.upper())
    sentences = (re.findall(r"[A-Z]+", sentence) for sentence in re.split(r"[.\n]", without_apostrophes))
    return [words for words in sentences if words]


def prime_sum(words: list[str]) -> int:
    return sum(RUNE_PRIMES[value] for word in words for value in runas.key_values(word))


def main() -> None:
    (path,) = read_arguments("uso: somar_frases.py solucao.txt", 1)
    short_sentence_results = []
    for words in sentences_in(read_text(path)):
        total = prime_sum(words)
        print(f"{total:6} {'primo' if is_prime(total) else '     '}  {' '.join(words)}")
        if len(words) <= SHORT_SENTENCE_WORDS:
            short_sentence_results.append(is_prime(total))
    print(f"\nFrases de até {SHORT_SENTENCE_WORDS} palavras com soma prima: "
          f"{sum(short_sentence_results)} de {len(short_sentence_results)}")
    print("Referência: nas páginas resolvidas, cerca de 2 em cada 3; por acaso, 1 em cada 6.")


if __name__ == "__main__":
    main()
