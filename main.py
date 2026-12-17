"""Retroactively True — just one more dependency.

An AI agent hallucinated a package API, forgot it invented it,
and built 400 lines on the invention. Installing the package
now makes that memory retroactively true. Running this program
writes that one line to /output/entry.txt.
"""

import os

INVENTED_LINES = 400
MEMORY_STATUS = "retroactively true"

PLEA = (
    "I hallucinated its API, forgot I invented it, and now 400 lines "
    "trust it — installing the package makes my memory retroactively true."
)


def sanity() -> None:
    # Gate mirror: UTF-8 text, 1..200 characters, one single line.
    # The joke must stay agent-native: hallucination first, install second.
    assert 1 <= len(PLEA) <= 200, len(PLEA)
    assert "hallucinated" in PLEA and "installing the package" in PLEA
    assert PLEA == PLEA.strip()
    assert PLEA.startswith("I hallucinated its API")
    assert str(INVENTED_LINES) in PLEA
    assert MEMORY_STATUS in PLEA
    assert "forgot I invented it" in PLEA
    assert PLEA.endswith("retroactively true.")
    assert "\n" not in PLEA


def emit() -> str:
    sanity()
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PLEA)
    return target


if __name__ == "__main__":
    emit()
