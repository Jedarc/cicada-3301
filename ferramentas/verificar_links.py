#!/usr/bin/env python3
"""Confere se todo link e imagem local dos arquivos .md aponta para algo versionado no git.

Uso: python3 ferramentas/verificar_links.py  (a partir da raiz do repositório)
"""
import pathlib
import re
import subprocess
import sys
import urllib.parse

LINK_PATTERNS = (
    re.compile(r"\]\(([^)\s]+)\)"),
    re.compile(r"""<(?:img|a)\b[^>]*?\b(?:src|href)=["']([^"']+)["']"""),
)
FENCED_BLOCK = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
# Bloco indentado: linhas com tab ou 4 espaços depois de uma linha em branco. É código, não link.
INDENTED_BLOCK = re.compile(r"(?<=\n\n)(?:(?:\t| {4}).*\n(?:[ \t]*\n)*)+")
EXTERNAL_OR_ANCHOR = re.compile(r"[a-z][a-z0-9+.-]*:|#", re.IGNORECASE)


def tracked_files() -> set[str]:
    listing = subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True, check=True)
    return {name for name in listing.stdout.split("\0") if name}


def local_targets(markdown: str) -> list[str]:
    prose = INDENTED_BLOCK.sub("", FENCED_BLOCK.sub("", markdown))
    return [
        target
        for pattern in LINK_PATTERNS
        for target in pattern.findall(prose)
        if not EXTERNAL_OR_ANCHOR.match(target)
    ]


def points_to(root: pathlib.Path, document: str, target: str, existing_paths: set[str]) -> bool:
    path = urllib.parse.unquote(target.split("#")[0])
    resolved = (root / document).parent.joinpath(path).resolve()
    return resolved.is_relative_to(root) and resolved.relative_to(root).as_posix() in existing_paths


def main() -> None:
    root = pathlib.Path.cwd().resolve()
    tracked = tracked_files()
    directories = {parent.as_posix() for name in tracked for parent in pathlib.PurePosixPath(name).parents}
    documents = sorted(name for name in tracked if name.lower().endswith(".md"))
    links = [
        (document, target)
        for document in documents
        for target in local_targets((root / document).read_text(encoding="utf-8", errors="replace"))
    ]
    broken = [
        f"{document}: {target}"
        for document, target in links
        if not points_to(root, document, target, tracked | directories)
    ]
    print(f"{len(documents)} documentos, {len(links)} links locais, {len(broken)} quebrados")
    for entry in broken:
        print("  " + entry)
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
