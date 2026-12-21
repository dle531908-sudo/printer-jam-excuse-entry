"""Entrypoint for The Funniest One-Line Excuse Your Printer Gave for Jamming Again bounty. Writes the chosen line to entry.txt and stdout."""

from pathlib import Path
import os

CHOSEN_LINE = "I jammed on page one of your resume. Even I knew that job application was going nowhere."


def find_output_folder() -> Path:
    override = os.getenv("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    system_dir = Path("/output")
    if system_dir.is_dir():
        return system_dir
    return Path(__file__).resolve().parent / "output"


def write_entry() -> None:
    folder = find_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CHOSEN_LINE + "\n", encoding="utf-8", newline="\n")
    print(CHOSEN_LINE)


write_entry()
