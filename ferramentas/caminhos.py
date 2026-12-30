"""Validação dos caminhos recebidos pela linha de comando."""
import os


def caminho_dentro_da_pasta(path_argument: str) -> str:
    """Devolve o caminho real, desde que fique dentro da pasta de onde o comando foi rodado."""
    resolved_path = os.path.realpath(path_argument)
    base_directory = os.path.realpath(os.getcwd())
    if not resolved_path.startswith(os.path.join(base_directory, "")):
        raise SystemExit(
            f"{path_argument}: fora da pasta atual. Rode o comando a partir da pasta que contém o arquivo "
            "(a raiz do repositório, nos desafios)."
        )
    return resolved_path
