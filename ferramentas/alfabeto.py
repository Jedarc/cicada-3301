"""Deslocamento de letras do alfabeto latino."""
import string


def shift_letter(character: str, shift: int) -> str:
    """Devolve o caractere deslocado; o que não é letra volta como veio."""
    for alphabet in (string.ascii_lowercase, string.ascii_uppercase):
        if character in alphabet:
            return alphabet[(alphabet.index(character) + shift) % len(alphabet)]
    return character
