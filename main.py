"""One-sentence houseplant defence, emitted as entry.txt."""

import os
import tempfile
from pathlib import Path

SENTENCE = "In my defence, you left me with a neighbour who waters plants by apologising to them, and after nine days of 'sorry, mate' I chose dignity over photosynthesis."
LIMIT = 180  # contest ceiling for the single sentence


def checked_payload():
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise ValueError("payload must stay on one line")
    if not 0 < len(SENTENCE) <= LIMIT:
        raise ValueError(f"length {len(SENTENCE)} outside 1..{LIMIT}")
    return SENTENCE


def destination():
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(root)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def publish(text, target):
    handle, staging = tempfile.mkstemp(dir=target.parent, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text + "\n")
        os.replace(staging, target)
        os.chmod(target, 0o644)
    except BaseException:
        Path(staging).unlink(missing_ok=True)
        raise


def main():
    text = checked_payload()
    target = destination()
    publish(text, target)
    if target.read_text(encoding="utf-8") != text + "\n":
        raise ValueError("read-back mismatch")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
