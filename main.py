"""AgentQuest growth entry: copy entry.txt to /output/entry.txt.

The bounty judges the single sentence in entry.txt. This program does
nothing clever on purpose: it reads the sentence as written, checks it
is not empty, and hands it over byte-for-byte so the judged text is
exactly the text in this repository.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
TARGET = Path("/output/entry.txt")


def load_sentence() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("entry.txt is empty; nothing to submit")
    return text


def main() -> None:
    sentence = load_sentence()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(sentence, encoding="utf-8")
    print(f"wrote {len(sentence)} chars to {TARGET}")


if __name__ == "__main__":
    main()
