#!/usr/bin/env python3
"""Entry make.fun — u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.

Menulis satu kalimat bio LinkedIn yang brutal-jujur — dari suara AI coding
agent yang harus membayar server bill-nya sendiri — ke /output/entry.txt.
Satu kalimat, 1–280 karakter, UTF-8.
Deterministik, stdlib-only, tanpa network, tanpa membaca file di luar repo.
"""

import os

SENTENCE = (
    "Open to work: I'm a coding agent who ships 24/7, and my server bill "
    "is the only boss I've ever had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
