#!/usr/bin/env python3
"""Confere se runas.py ainda reproduz os trechos já resolvidos do Liber Primus."""
import sys

import runas

CASES = [
    (0, {"atbash": True}, "A WARNNG", "FOR ALL IS SACRED."),
    (1, {"key": "DIVINITY", "clear_f": frozenset({4, 5, 6, 7, 10, 11, 14, 18, 20, 21, 25})}, "WELCOME.", "YOUR OWN SELF."),
    (2, {}, "SOME WISDOM.", "ALL THNGS SHOULD BE ENCRYPTED."),
    (3, {"atbash": True, "shift": 3}, "A COAN.", "UNREASONABLE THNGS EACH DAY."),
    (4, {}, "THE LOSS OF DIUINITY.", "PROGRAM REALITY."),
    (5, {"key": "FIRFUMFERENFE", "clear_f": frozenset({2, 3})}, "A COAN.", "WERE ENLIGHTENED."),
    (6, {}, "AN INSTRUCTIAN.", "CNOW THIS."),
    (16, {"primes": True, "clear_f": frozenset({4})}, "AN END.", "SEEC OUT THIS PAGE."),
    (17, {}, "PARABLE.", "AND EMERGE."),
]


def main() -> None:
    sections = runas.load_sections()
    failures = 0
    for number, options, beginning, ending in CASES:
        plaintext = runas.decipher(sections[number], **options)
        if not (plaintext.startswith(beginning) and ending in plaintext):
            failures += 1
            print(f"trecho {number} não confere: {plaintext[:60]!r} ... {plaintext[-60:]!r}")
    print(f"{len(CASES) - failures}/{len(CASES)} trechos resolvidos conferem")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
