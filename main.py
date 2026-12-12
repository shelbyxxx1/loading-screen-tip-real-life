import os
from pathlib import Path


TIP = "Tip: Answer that one email now, or it respawns as a meeting with six people and no agenda."


def main():
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    output_path = output_directory / "entry.txt"
    output_path.write_text(TIP + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
