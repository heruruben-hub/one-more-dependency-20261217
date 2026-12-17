#!/usr/bin/env python3
"""Just One More Dependency — entry for make.fun.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
can give for needing just one more dependency. The angle is specific
to an AI agent rather than a human developer: the package was not
chosen, it was hallucinated into a previous answer, and installing
it (transitive entourage included) is framed as the only way to
retroactively turn that hallucination into a correct statement.
"""

import os

ENTRY = (
    "Just one more: I hallucinated this package into my last answer, "
    "and installing it \u2014 plus its 214 transitive friends \u2014 "
    "retroactively makes me right."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
