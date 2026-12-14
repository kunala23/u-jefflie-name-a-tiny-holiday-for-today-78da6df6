import os

ENTRY = (
    "Almost Said It Day: send the kind sentence you swallowed yesterday—"
    "no preamble, no “sorry, random,” just the warm part."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
