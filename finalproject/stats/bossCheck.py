import re

bossStats = re.compile(
    r"(?P<Boss>\[B\] (\w+) - HP: (\d+) - Attack: (\w+) - Damage: (\d+) - Support: (\w+) - Amount: (\d+))"
)

def parseCheck (file: str) -> list:
    """Parses a file for the text line stating the boss stats using the compiler above, 
    and returns either a list of the boss's stats or nothing if the line wasn't found."""
    try: #taken from safe_read()
        with open(file, encoding="utf-8") as f:
            for text in f:
                m = bossStats.match(text)
                if m:
                    print("Text line found")

                    nf = str(m.groupdict()).index("[B]")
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
                    dl = str(m.groupdict()).index(" - Support:")
                    df = df + 8
                    attackD = int(str(m.groupdict())[df:dl])

                    sf = str(m.groupdict()).index("Support:")
                    sl = str(m.groupdict()).index(" - Amount:")
                    sf = sf + 9
                    supportN = (str(m.groupdict())[sf:sl])

                    saf = str(m.groupdict()).index("Amount:")
                    saf = saf + 8
                    supportA = int(str(m.groupdict())[saf:saf + 2])
                    
                    bossList = [name, hp, attackN, attackD, supportN, supportA]
                    
                    return bossList
                print(m.groupdict()) if m else print
            print("Boss check passed")
    except FileNotFoundError:
        print("Error: Could not find file or text line. Check failed")