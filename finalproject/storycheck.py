#the code used to check if the story file entered in the cli is compatible
import re
from collections import Counter, defaultdict

storyLevels = re.compile(
    r"(?P<Lvls>Levels: \d{2})"
)
enemyStats = re.compile(
    r"(?P<Enemy>\[E\] (\w+) - HP: (\d+) - Attack: (\w+) - Damage: (\d+))"
)
bossStats = re.compile(
    r"(?P<Boss>\[B\] (\w+) - HP: (\d+) - Attack: (\w+) - Damage: (\d+) - Support: (\w+) - Amount: (\d+))"
)

def parseLevelCheck (file: str) -> str:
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

def parseEnemyCheck (file: str) -> list:
    """Parses a file for the text line stating the enemy stats using the compiler above, 
    and returns either a list of enemy stats or a string stating the line wasn't found."""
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
                print(m.groupdict()) if m else print ("Check failed: Line not found")
            print("Enemy check passed")
    except FileNotFoundError:
        print("Error: Could not find file or text line. Check failed")

def parseBossCheck (file: str) -> list:
    """Parses a file for the text line stating the boss stats using the compiler above, 
    and returns either a list of the boss's stats or a string stating the line wasn't found."""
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