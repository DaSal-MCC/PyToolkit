import re

enemyStats = re.compile(
    r"(?P<Enemy>\[E\] (\w+) - HP: (\d+) - Attack: (\w+) - Damage: (\d+))"
)

def parseCheck (file: str) -> list:
    """Parses a file for the text line stating the enemy stats using the compiler above, 
    and returns either a list of enemy stats or nothing if the line wasn't found."""
    try: #taken from safe_read()
        with open(file, encoding="utf-8") as f:
            for text in f:
                m = enemyStats.match(text)
                if m:
                    print("Text line found")

                    nf = str(m.groupdict()).index("[E]")
                    nl = str(m.groupdict()).index("-")
                    nf = nf + 4
                    nl = nl - 1
                    name = (str(m.groupdict())[nf:nl])

                    af = str(m.groupdict()).index("HP:")
                    al = str(m.groupdict()).index(" - Attack:")
                    af = af + 4
                    hp = int(str(m.groupdict())[af:al])

                    atf = str(m.groupdict()).index("Attack:")
                    atl = str(m.groupdict()).index(" - Damage:")
                    atf = atf + 8
                    attackN = (str(m.groupdict())[atf:atl])

                    df = str(m.groupdict()).index("Damage:")
                    df = df + 8
                    attackD = int(str(m.groupdict())[df:df + 2])

                    enemyList = [name, hp, attackN, attackD]

                    return enemyList
                print(m.groupdict()) if m else print
            print("Enemy check passed")
    except FileNotFoundError:
        print("Error: Could not find file or text line. Check failed")