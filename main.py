"""Quantum One-Liner Sprint entry.

A single quip about a quantum alibi: being in two places at once,
and the police ending up with twice as many witnesses.
"""

import os

QUANTUM_QUIP = (
    "My quantum alibi placed me in two spots at once, and somehow "
    "that handed the police twice as many witnesses."
)

# The sealed scorer wants between 1 and 280 characters of plain text.
if not 1 <= len(QUANTUM_QUIP) <= 280:
    raise SystemExit("quantum quip is outside the 1-280 character window")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(QUANTUM_QUIP)
