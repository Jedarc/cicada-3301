#!/usr/bin/env python3
"""Translitera e decifra trechos do Liber Primus pela Gematria Primus.

Exemplos:
  ferramentas/runas.py --listar
  ferramentas/runas.py --trecho 0 --atbash
  ferramentas/runas.py --trecho 4 --chave DIVINITY --f-em-claro 2,5
  ferramentas/runas.py --texto "ᚱ-ᛝᚱᚪᛗᚹ" --deslocamento 3

Os trechos são as divisões "$" da transcrição, numeradas a partir de 0.
"""
import argparse
import itertools
import pathlib
import re
import sys

TRANSCRIPTION = pathlib.Path(__file__).resolve().parent.parent / "artefatos/liber-primus/transcricao-runas.txt"
RUNES = "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"
LETTERS = ["F", "U", "TH", "O", "R", "C", "G", "W", "H", "N", "I", "J", "EO", "P", "X", "S",
           "T", "B", "E", "M", "L", "NG", "OE", "D", "A", "AE", "Y", "IA", "EA"]
# Grafias aceitas em uma chave e que não têm runa própria.
ALIASES = {"K": "C", "V": "U", "Z": "S", "Q": "C", "ING": "NG", "IO": "IA"}


def load_sections() -> list[str]:
    text = TRANSCRIPTION.read_text(encoding="utf-8")
    body = text[text.index("Page     : %") + len("Page     : %"):]
    return [section for section in body.split("$") if any(character in RUNES for character in section)]


def key_values(word: str) -> list[int]:
    spellings = {**{letters: index for index, letters in enumerate(LETTERS)},
                 **{alias: LETTERS.index(target) for alias, target in ALIASES.items() if target in LETTERS}}
    values, position, word = [], 0, word.upper()
    while position < len(word):
        for size in (3, 2, 1):
            if word[position:position + size] in spellings:
                values.append(spellings[word[position:position + size]])
                position += size
                break
        else:
            sys.exit(f"letra sem runa na chave: {word[position]}")
    return values


def totient_of_primes():
    """Gera totiente(primo) = primo - 1 para cada primo, em ordem."""
    found: list[int] = []
    for candidate in itertools.count(2):
        if all(candidate % prime for prime in found):
            found.append(candidate)
            yield candidate - 1


def decipher(section: str, atbash: bool = False, shift: int = 0, key: str | None = None,
             primes: bool = False, clear_f: frozenset[int] = frozenset()) -> str:
    stream = itertools.cycle(key_values(key)) if key else totient_of_primes() if primes else itertools.repeat(0)
    output, f_count = [], 0
    for character in section:
        if character in RUNES:
            index = RUNES.index(character)
            if index == 0:
                f_count += 1
                if f_count in clear_f:  # F deixado em claro: não consome a chave
                    output.append("F")
                    continue
            if atbash:
                index = len(RUNES) - 1 - index
            output.append(LETTERS[(index - next(stream) + shift) % len(RUNES)])
        elif character == "-":
            output.append(" ")
        elif character == ".":
            output.append(". ")
        elif character == "&":
            output.append("\n")
        elif character.isalnum():
            output.append(character)
    return re.sub(r"\n\s*\n+", "\n", "".join(output)).strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--listar", action="store_true", help="mostra os trechos e o começo de cada um")
    source.add_argument("--trecho", type=int, help="número do trecho")
    source.add_argument("--texto", help="runas digitadas diretamente")
    parser.add_argument("--atbash", action="store_true", help="inverte o alfabeto antes do resto")
    parser.add_argument("--deslocamento", type=int, default=0, help="soma N a cada runa (módulo 29)")
    stream = parser.add_mutually_exclusive_group()
    stream.add_argument("--chave", help="Vigenère: subtrai a chave, repetida")
    stream.add_argument("--primos", action="store_true", help="subtrai primo - 1, um primo por runa")
    parser.add_argument("--f-em-claro", default="", help="quais runas F (1ª, 2ª...) não são cifradas, ex.: 2,5")
    arguments = parser.parse_args()

    sections = load_sections()
    if arguments.listar:
        for number, section in enumerate(sections):
            runes = [character for character in section if character in RUNES]
            print(f"{number:2}  {len(runes):5} runas  {''.join(runes[:20])}")
        return
    if arguments.trecho is not None and not 0 <= arguments.trecho < len(sections):
        sys.exit(f"trecho fora do intervalo 0 a {len(sections) - 1}")
    section = arguments.texto if arguments.texto is not None else sections[arguments.trecho]
    clear_f = frozenset(int(item) for item in arguments.f_em_claro.split(",") if item.strip())
    print(decipher(section, arguments.atbash, arguments.deslocamento, arguments.chave, arguments.primos, clear_f))


if __name__ == "__main__":
    main()
