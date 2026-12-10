#module used to check and return the stats of the warriors used to play the game

import re
from collections.abc import Iterator

characterStats = re.compile(
    r"(?P<Character>\((\w+)\) (\d+) HP, (\d+) Attack, Support - (\w+))"
)

def read_lines(file: str) -> Iterator[str]:
    """Yield stripped lines from a story file (paired with check_lines)"""
    with open(file, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")

def check_lines(file: str) -> str:
    """Checks the amount of lines in a file. Returns error if the file is too large, or nothing if it's 7 lines or less."""
    lineAmt = sum(1 for _ in read_lines(file))
    if lineAmt > 1:
        print(f"This file is too large. It should only be 1 line (This file has {lineAmt} lines.)")
        print("Shorten the file and try again, or try a different file.")
        return "error"

def parseCheck (file: str) -> list:
    """Parses a file for the text line stating the character stats using the compiler above, 
    and returns either a list of the character's stats or nothing if the line wasn't found."""
    if check_lines(file) == "error":
        return

    try: #taken from safe_read()
        with open(file, encoding="utf-8") as f:
            for text in f:
                m = characterStats.match(text)
                if m:
                    print("Text line found")
                    print(m.groupdict())

                    nf = str(m.groupdict()).index("(")
                    nf = nf + 1
                    nl = str(m.groupdict()).index(")")
                    name = (str(m.groupdict())[nf:nl])

                    af = str(m.groupdict()).index(")")
                    af = af + 1
                    al = str(m.groupdict()).index("HP, ")
                    al = al - 1
                    hp = int(str(m.groupdict())[af:al])

                    df = str(m.groupdict()).index("HP, ")
                    dl = str(m.groupdict()).index("Attack, ")
                    df = df + 4
                    attackD = int(str(m.groupdict())[df:dl])

                    sf = str(m.groupdict()).index("Support - ")
                    sl = len(str(m.groupdict())) - 2
                    sf = sf + 10
                    support = (str(m.groupdict())[sf:sl])
                    
                    characterList = [name, hp, attackD, support]
                    
                    return characterList
                print(m.groupdict()) if m else print
            print("End of character check")
    except FileNotFoundError:
        print("Error: Could not find file or text line. Check failed")