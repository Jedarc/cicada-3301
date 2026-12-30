"""Leitura dos argumentos e arquivos recebidos pela linha de comando."""
import os
import pathlib
import sys


def read_arguments(usage: str, *accepted_counts: int) -> list[str]:
    arguments = sys.argv[1:]
    if len(arguments) not in accepted_counts:
        sys.exit(usage)
    return arguments


def path_inside_current_directory(path_argument: str) -> pathlib.Path:
    # Impede que quem monta o comando (um agente de IA, por exemplo) alcance arquivos de fora.
    resolved_path = os.path.realpath(path_argument)
    base_directory = os.path.realpath(os.getcwd())
    if not resolved_path.startswith(os.path.join(base_directory, "")):
        sys.exit(
            f"{path_argument}: fora da pasta atual. Rode o comando a partir da pasta que contém o arquivo "
            "(a raiz do repositório, nos desafios)."
        )
    return pathlib.Path(resolved_path)


def read_text(path_argument: str) -> str:
    return path_inside_current_directory(path_argument).read_text(encoding="utf-8", errors="replace")
