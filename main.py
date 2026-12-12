"""Write one deterministic adult-life loading tip and verify its saved text."""

import os
from pathlib import Path


TIP = "Tip: Answer that one email now, or it respawns as a meeting with six people and no agenda."


def main():
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    output_path = output_directory / "entry.txt"
    output_path.write_text(TIP + "\n", encoding="utf-8", newline="\n")
    written_content = output_path.read_text(encoding="utf-8")
    assert written_content == TIP + "\n"
    written_tip = written_content[:-1]
    assert written_tip == TIP
    assert 1 <= len(written_tip) <= 160
    assert len(written_tip.split()) <= 25


if __name__ == "__main__":
    main()
