from pathlib import Path


def main() -> None:
    line = "Every time you ask what I'm working on in stand-up, my wavefunction collapses to ‘updating Jira.’"
    Path("/output/entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
