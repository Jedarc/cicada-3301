#!/usr/bin/env python3
"""Translitera e decifra trechos do Liber Primus pela Gematria Primus.

Exemplos:
  ferramentas/runas.py --listar
  ferramentas/runas.py --trecho 0 --atbash
  ferramentas/runas.py --trecho 4 --chave DIVINITY --f-em-claro 2,5
  ferramentas/runas.py --texto "ᚱ-ᛝᚱᚪᛗᚹ" --deslocamento 3
  ferramentas/runas.py --trecho 1 --palpite "WELCOME"

Os trechos são as divisões "$" da transcrição, numeradas a partir de 0.
"""
import argparse
import itertools
import pathlib
import re
import sys
from collections.abc import Iterator

TRANSCRIPTION = pathlib.Path(__file__).resolve().parent.parent / "artefatos/liber-primus/transcricao-runas.txt"
TRANSCRIPTION_HEADER_END = "Page     : %"
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LETTERS = ["F", "U", "TH", "O", "R", "C", "G", "W", "H", "N", "I", "J", "EO", "P", "X", "S",
           "T", "B", "E", "M", "L", "NG", "OE", "D", "A", "AE", "Y", "IA", "EA"]
# Grafias aceitas em uma chave e que não têm runa própria.
ALIASES = {"K": "C", "V": "U", "Z": "S", "Q": "C", "ING": "NG", "IO": "IA"}
SPELLINGS = {
    **{letters: index for index, letters in enumerate(LETTERS)},
    **{alias: LETTERS.index(target) for alias, target in ALIASES.items()},
}
SEPARATORS = {"-": " ", ".": ". ", "&": "\n"}


def load_sections() -> list[str]:
    text = TRANSCRIPTION.read_text(encoding="utf-8")
    body = text.partition(TRANSCRIPTION_HEADER_END)[2]
    return [section for section in body.split("$") if runes_in(section)]


def runes_in(section: str) -> str:
    return "".join(character for character in section if character in RUNES)


def key_values(word: str) -> list[int]:
    remaining = word.upper()
    values = []
    while remaining:
        # A grafia mais longa vence: "TH" é uma runa só, não T seguido de H.
        spelling = next((remaining[:size] for size in (3, 2, 1) if remaining[:size] in SPELLINGS), None)
        if spelling is None:
            sys.exit(f"letra sem runa na chave: {remaining[0]}")
        values.append(SPELLINGS[spelling])
        remaining = remaining[len(spelling):]
    return values


def totient_of_primes() -> Iterator[int]:
    """Gera primo - 1 para cada primo, em ordem."""
    primes: list[int] = []
    for candidate in itertools.count(2):
        if all(candidate % prime for prime in primes):
            primes.append(candidate)
            yield candidate - 1


def subtraction_stream(key: str | None, primes: bool) -> Iterator[int]:
    if key:
        return itertools.cycle(key_values(key))
    return totient_of_primes() if primes else itertools.repeat(0)


def decipher(section: str, atbash: bool = False, shift: int = 0, key: str | None = None,
             primes: bool = False, clear_f: frozenset[int] = frozenset()) -> str:
    subtractions = subtraction_stream(key, primes)
    f_runes_seen = 0
    output = []
    for character in section:
        if character not in RUNES:
            output.append(SEPARATORS.get(character, character if character.isalnum() else ""))
            continue
        index = RUNES.index(character)
        if index == 0:
            f_runes_seen += 1
            if f_runes_seen in clear_f:  # F deixado em claro não consome a chave
                output.append(LETTERS[0])
                continue
        if atbash:
            index = len(RUNES) - 1 - index
        output.append(LETTERS[(index - next(subtractions) + shift) % len(RUNES)])
    return re.sub(r"\n\s*\n+", "\n", "".join(output)).strip()


def recover_key(section: str, guess: str) -> str:
    """Devolve a chave que faria o começo do trecho decifrar para o texto adivinhado."""
    cipher_values = [RUNES.index(rune) for rune in runes_in(section)]
    return "".join(LETTERS[(cipher - plain) % len(RUNES)]
                   for cipher, plain in zip(cipher_values, key_values("".join(guess.split()))))


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--listar", action="store_true", help="mostra os trechos e o começo de cada um")
    source.add_argument("--trecho", type=int, help="número do trecho")
    source.add_argument("--texto", help="runas digitadas diretamente")
    parser.add_argument("--atbash", action="store_true", help="inverte o alfabeto antes do resto")
    parser.add_argument("--deslocamento", type=int, default=0, help="soma N a cada runa (módulo 29)")
    subtraction = parser.add_mutually_exclusive_group()
    subtraction.add_argument("--chave", help="Vigenère: subtrai a chave, repetida")
    subtraction.add_argument("--primos", action="store_true", help="subtrai primo - 1, um primo por runa")
    parser.add_argument("--f-em-claro", default="", help="quais runas F (1ª, 2ª...) não são cifradas, ex.: 2,5")
    parser.add_argument("--palpite", help="texto que você acha que abre o trecho: mostra a chave que isso exigiria")
    return parser.parse_args()


def list_sections(sections: list[str]) -> None:
    for number, section in enumerate(sections):
        runes = runes_in(section)
        print(f"{number:2}  {len(runes):5} runas  {runes[:20]}")


def section_by_number(sections: list[str], number: int) -> str:
    if not 0 <= number < len(sections):
        sys.exit(f"trecho fora do intervalo 0 a {len(sections) - 1}")
    return sections[number]


def main() -> None:
    arguments = parse_arguments()
    sections = load_sections()
    if arguments.listar:
        list_sections(sections)
        return
    section = arguments.texto
    if section is None:
        section = section_by_number(sections, arguments.trecho)
    if arguments.palpite:
        print(recover_key(section, arguments.palpite))
        return
    clear_f = frozenset(int(position) for position in arguments.f_em_claro.split(",") if position.strip())
    print(decipher(section, arguments.atbash, arguments.deslocamento, arguments.chave, arguments.primos, clear_f))


if __name__ == "__main__":
    main()
