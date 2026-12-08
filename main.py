#!/usr/bin/env python3
"""Copy the AgentQuest growth one-sentence entry into /output/entry.txt."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
DEST = Path("/output/entry.txt")


def main() -> None:
    raw = SOURCE.read_text(encoding="utf-8")
    if not raw.strip():
        raise SystemExit("entry.txt is empty; refusing to write an empty entry")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(raw, encoding="utf-8")
    print(f"wrote {len(raw.encode('utf-8'))} bytes to {DEST}")


if __name__ == "__main__":
    main()
