import re

storyLevels = re.compile(
    r"(?P<Lvls>Levels: \d{2})"
)

def parseCheck (file: str) -> str:
    """Parses a file for the text line stating the amount of levels using the compiler above, 
    and returns a string based on whether it was found."""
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