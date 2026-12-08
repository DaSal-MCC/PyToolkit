#the code used to check if the character file entered in the cli is compatible
import re

characterStats = re.compile(
    r"(?P<Character>\((\w+)\) (\d+) HP, (\d+) Attack, Support - (\w+))"
)

def parseCharCheck (file):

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
                print(m.groupdict()) if m else print#("None")
            print("End of character check")
    except FileNotFoundError:
        print("Error: Could not find file or file does not exist")
