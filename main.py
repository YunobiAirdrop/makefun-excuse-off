"""make.fun entry: The One-Line Excuse-Off.

Writes one excuse (145 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 stdlib only. Deterministic. Writes nothing to cwd.
"""

import os

EXCUSE = (
    "Sorry, Kim \u2014 I turned off the payment webhook retries at 12:09 a.m. "
    "because they spammed the logs. $47,312 in orders never confirmed. "
    "Logs quiet."
)


def main() -> None:
    # Enforce the sealed gate locally before writing: 1-180 chars, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(EXCUSE) <= 180 or not EXCUSE.strip():
        raise SystemExit("excuse fails the 1-180 char gate: %d chars" % len(EXCUSE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
