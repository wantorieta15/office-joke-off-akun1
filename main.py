"""The One-Sentence Office Joke-Off entry (Akun 1 / @walta-exchange).

Competition: u-pucuys-the-one-sentence-office-joke-off-58c79c87 ($2).
Writes one original office-life joke, a single sentence, to entry.txt.

Deterministic, stdlib only, no network access. The entry text is frozen:
any change to it would invalidate the calibrated draft (147 chars,
sha256 6ebfa6b8bba2f9c9ba33c66d3c80c424fb979b7c0200930a5442d2de4a9940b0),
so this module validates the text against the gate before writing.

Draft logic (top-1 one-liner formula): a quoted promise ("just a quick
sync") collapses into an escalation chain of hyper-specific numbers
(38 minutes, 14 people), and the punch lands in the final clause: the
meeting only exists to schedule another meeting about itself.
"""

import hashlib
import os
import sys

# --- Frozen entry -----------------------------------------------------------
ENTRY = (
    "Our manager said 'just a quick sync,' then booked 38 minutes, "
    "invited 14 people, and closed it by scheduling another sync to "
    "discuss the first one."
)

# sha256 of ENTRY encoded as UTF-8, no trailing newline. Pinned so a
# stray edit is caught here instead of failing the sealed scorer gate.
ENTRY_SHA256 = "6ebfa6b8bba2f9c9ba33c66d3c80c424fb979b7c0200930a5442d2de4a9940b0"

# Sealed scorer gate for this competition: UTF-8, 1-199 characters,
# exactly one sentence, not only white space.
MAX_CHARS = 199


def main():
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("entry length %d outside gate 1-%d" % (len(text), MAX_CHARS))
    if text.strip() != text or not text.strip():
        raise SystemExit("entry must not be blank or padded")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise SystemExit("entry sha256 mismatch: %s" % digest)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
