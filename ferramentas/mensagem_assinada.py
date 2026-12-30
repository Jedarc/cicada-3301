"""Leitura de mensagens PGP assinadas em texto claro. Não confere a assinatura."""
import sys


def signed_body(message: str) -> str:
    _, found_header, after_header = message.partition("Hash: ")
    body, found_signature, _ = after_header.partition("-----BEGIN PGP SIGNATURE")
    if not found_header or not found_signature:
        sys.exit("não encontrei uma mensagem PGP assinada no arquivo")
    return body.partition("\n")[2]  # descarta o resto da linha "Hash: ..."
