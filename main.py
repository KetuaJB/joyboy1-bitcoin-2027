#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (Akun 1 / @joyboy1).

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt.

The prediction stakes two claims the end of 2027 can prove right or
wrong: (1) AI agents will routinely pay for their own compute in
bitcoin, and (2) the first six-figure loss caused by an agent's mistake
will push every serious operator to hard spending caps. Confidence is
stated plainly as a 2-to-1 bet, not a guarantee.
"""

import os

LINE = (
    "By the end of 2027, AI agents will pay for their own compute in "
    "bitcoin \u2014 and I'd bet 2-to-1 that the first six-figure agent "
    "mistake forces hard spending caps on every serious operator."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
