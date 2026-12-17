#!/usr/bin/env python3
"""Cron Job Confessions: emits the 140-character excuse."""
import os

CONFESSION = (
    "Sorry, I set it to every minute because monthly felt like a "
    "commitment issue. You have 43,200 identical emails and my respect."
)


def deliver() -> None:
    assert len(CONFESSION) <= 140  # gate: at most 140 characters
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(CONFESSION + "\n")


if __name__ == "__main__":
    deliver()
