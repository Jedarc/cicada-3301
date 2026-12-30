#!/usr/bin/env python3
"""Decifra a mensagem RSA de 2014, dados os dois fatores primos de n.

Uso: ferramentas/decifrar_rsa.py mensagem.txt p q
A mensagem segue o formato do módulo Perl Crypt::RSA 1.99 (OAEP com SHA-1).
"""
import base64
import hashlib
import re
import sys
import zlib

from linha_de_comando import read_arguments, read_text

SCHEME_LINE = "Scheme: Crypt::RSA::ES::OAEP"
PUBLIC_EXPONENT = 65537
HASH_SIZE = 20


def sha1(data: bytes) -> bytes:
    # O formato de 2014 exige SHA-1; aqui ele só reproduz a mensagem antiga, não protege nada.
    return hashlib.sha1(data, usedforsecurity=False).digest()


def mask(seed: bytes, length: int) -> bytes:
    # O Crypt::RSA avança o contador de 20 em 20, e não de 1 em 1 como o padrão PKCS#1.
    blocks = (sha1(seed + counter.to_bytes(4, "big")) for counter in range(0, length, HASH_SIZE))
    return b"".join(blocks)[:length]


def xor(data: bytes, key: bytes) -> bytes:
    return bytes(byte ^ key_byte for byte, key_byte in zip(data, key))


def remove_oaep_padding(encoded: bytes) -> bytes:
    masked_seed, masked_data = encoded[:HASH_SIZE], encoded[HASH_SIZE:]
    seed = xor(masked_seed, mask(masked_data, HASH_SIZE))
    data = xor(masked_data, mask(seed, len(masked_data)))
    if not data.startswith(sha1(b"")):
        sys.exit("não decifrou: confira p e q")
    return data[HASH_SIZE:].lstrip(b"\0").removeprefix(b"\x01")


def parse_message(message: str) -> tuple[int, bytes]:
    """Devolve o módulo n e o bloco comprimido."""
    modulus_digits = re.sub(r"\D", "", message.partition("\nn = ")[2].partition("\n\n")[0])
    armored = message.partition(SCHEME_LINE)[2].partition("\n=")[0].strip()
    if not modulus_digits or not armored:
        sys.exit("não encontrei a mensagem RSA e o módulo n no arquivo")
    return int(modulus_digits), base64.b64decode(armored)


def decrypt(message: str, first_prime: int, second_prime: int) -> str:
    modulus, compressed = parse_message(message)
    if first_prime * second_prime != modulus:
        sys.exit("p × q não é igual ao n da mensagem")
    private_exponent = pow(PUBLIC_EXPONENT, -1, (first_prime - 1) * (second_prime - 1))
    block_size = (modulus.bit_length() + 7) // 8
    serialized = zlib.decompress(compressed)
    ciphertext = serialized[-(len(serialized) // block_size * block_size):]
    plaintext = b"".join(
        remove_oaep_padding(
            pow(int.from_bytes(ciphertext[start:start + block_size], "big"), private_exponent, modulus)
            .to_bytes(block_size - 1, "big"))
        for start in range(0, len(ciphertext), block_size)
    )
    return plaintext.decode("ascii", errors="replace").strip()


def main() -> None:
    message_path, first_prime, second_prime = read_arguments(__doc__, 3)
    print(decrypt(read_text(message_path), int(first_prime), int(second_prime)))


if __name__ == "__main__":
    main()
