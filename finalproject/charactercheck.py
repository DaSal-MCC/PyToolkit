#the code used to check if the character file entered in the cli is compatible
import re

characterStats = re.compile(
    r"(?P<Character>(\w+): (\d+) HP, (\d+) Attack, Support: (\w+))"
)

def parseCharCheck (file):
    try: #taken from safe_read()
        with open(file, encoding="utf-8") as f:
            for text in f:
                m = characterStats.match(text)
                if m:
                    print("Text line found")
                print(m.groupdict()) if m else print#("None")
            print("End of character check")
    except FileNotFoundError:
        print("Error: Could not find file or file does not exist")
