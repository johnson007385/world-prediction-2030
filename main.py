"""Funniest One-Line World Prediction for 2030 — make.fun entry.

Writes one funny yet eerily plausible plain-text prediction about everyday
human life in 2030 to /output/entry.txt. Deterministic, standard library
only: no randomness, no clock, no network, no model calls, no keys.
"""

import os

ENTRY = (
    "By 2030, couples won't fight about who forgot the dishes—they'll "
    "fight about whose AI assistant promised the other's assistant it "
    "would do them."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
