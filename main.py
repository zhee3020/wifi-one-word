import os
from pathlib import Path

ENTRY = "Archaeological — buffering a photo since the Bronze Age ended."


def validate(text):
    text = text.strip()
    assert text
    assert "\n" not in text
    assert 1 <= len(text) <= 180
    return text


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
