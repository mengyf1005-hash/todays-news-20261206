#!/usr/bin/env python3
"""Entry point for u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.

Writes the finished front page (a 1024x1024 PNG held in this repo) to
<output>/entry.png. The copy is byte-for-byte, with no network access,
no randomness and no re-encoding, so repeated runs produce identical
files.
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"
OUTPUT_NAME = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / OUTPUT_NAME
    shutil.copyfile(SOURCE_IMAGE, destination)
    # Guard against a truncated or partial copy: the entry must be
    # byte-identical to the image held in this repo.
    if sha256_of(destination) != sha256_of(SOURCE_IMAGE):
        raise SystemExit(f"copy mismatch: {destination} != {SOURCE_IMAGE}")
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
