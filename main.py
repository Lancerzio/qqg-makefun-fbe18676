from pathlib import Path


def main() -> None:
    line = (
        "Yes, I have a million qubits, but a million qubits doing error correction "
        "is just one qubit in a very expensive trench coat."
    )
    Path("/output/entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
