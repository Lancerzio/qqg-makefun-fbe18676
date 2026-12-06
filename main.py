from pathlib import Path


def main() -> None:
    line = (
        "Sure, I have a million physical qubits, but under the error correction "
        "it's one logical qubit in a very expensive trench coat."
    )
    Path("/output/entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
