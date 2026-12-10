#module used to check and return the total amount of levels in the game

import re
from collections.abc import Iterator

storyLevels = re.compile(
    r"(?P<Lvls>Levels: \d{2})"
)

def read_lines(file: str) -> Iterator[str]:
    """Yield stripped lines from a story file (paired with check_lines)"""
    with open(file, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")

def check_lines(file: str) -> str:
    """Checks the amount of lines in a file. Returns error if the file is too large, or nothing if it's 7 lines or less."""
    lineAmt = sum(1 for _ in read_lines(file))
    if lineAmt > 7:
        print(f"This file is too large. It should be a max of 7 lines (This file has {lineAmt} lines.)")
        print("Shorten the file and try again, or try a different file.")
        return "error"

def parseCheck (file: str) -> str:
    """Parses a file for the text line stating the amount of levels using the compiler above, 
    and returns a string based on whether it was found."""
    if check_lines(file) == "error":
        return

    try: #taken from safe_read()
        with open(file, encoding="utf-8") as f:
            for text in f:
                m = storyLevels.match(text)
                if m:
                    print("Text line found")
                return str(m.groupdict()) if m else print("Check failed: Line not found")
            print("Level check passed")
    except FileNotFoundError:
        print("Error: Could not find file or text line. Check failed")