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

ARMORED_PATTERN = re.compile(r"Scheme: Crypt::RSA::ES::OAEP\s+(.*?)\n=", re.DOTALL)
MODULUS_PATTERN = re.compile(r"^n = ([\d\\\s]+?)\n\s*\n", re.MULTILINE)
PUBLIC_EXPONENT = 65537
HASH_SIZE = hashlib.sha1().digest_size


def mask(seed: bytes, length: int) -> bytes:
    # O Crypt::RSA avança o contador de 20 em 20, e não de 1 em 1 como o padrão PKCS#1.
    blocks = (hashlib.sha1(seed + counter.to_bytes(4, "big")).digest() for counter in range(0, length, HASH_SIZE))
    return b"".join(blocks)[:length]


def xor(data: bytes, key: bytes) -> bytes:
    return bytes(byte ^ key_byte for byte, key_byte in zip(data, key))


def remove_oaep_padding(encoded: bytes) -> bytes:
    masked_seed, masked_data = encoded[:HASH_SIZE], encoded[HASH_SIZE:]
    seed = xor(masked_seed, mask(masked_data, HASH_SIZE))
    data = xor(masked_data, mask(seed, len(masked_data)))
    if not data.startswith(hashlib.sha1(b"").digest()):
        sys.exit("não decifrou: confira p e q")
    return data[HASH_SIZE:].lstrip(b"\0").removeprefix(b"\x01")


def decrypt(message: str, first_prime: int, second_prime: int) -> str:
    armored, modulus_text = ARMORED_PATTERN.search(message), MODULUS_PATTERN.search(message)
    if not armored or not modulus_text:
        sys.exit("não encontrei a mensagem RSA e o módulo n no arquivo")
    modulus = int(re.sub(r"\D", "", modulus_text.group(1)))
    if first_prime * second_prime != modulus:
        sys.exit("p × q não é igual ao n da mensagem")
    private_exponent = pow(PUBLIC_EXPONENT, -1, (first_prime - 1) * (second_prime - 1))
    block_size = (modulus.bit_length() + 7) // 8
    serialized = zlib.decompress(base64.b64decode(armored.group(1)))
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
