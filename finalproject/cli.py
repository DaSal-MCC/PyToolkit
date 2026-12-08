#python -m finalproject.cli intro
#python -m finalproject.cli analyze -f finalproject\storyFiles\sample.txt
#python -m finalproject.cli analyze -f finalproject\storyFiles\format.txt
import argparse
from .storycheck import (parseLevelCheck, parseEnemyCheck, parseBossCheck)
from .charactercheck import (parseCharCheck)
from .playgame import (play)

warrior1 = []
warrior2 = []
warrior3 = []
warrior4 = []

def build_parser():
    parser = argparse.ArgumentParser(description="Begin Game Program")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Check if a story file meets the requirements to be played, then runs the program")
    analyze.add_argument("-f", "--file", required=True, help="File from the storyFile folder")
    intro = sub.add_parser("intro", help="Prints the overview of the program")
    return parser

def main():
    args = build_parser().parse_args()

    if args.command == "intro":
        print("Welcome to the Custom Python RPG game maker!")
        print("Start by entering a level type below. Make sure it starts with finalproject\\storyFiles\\[file name]")
        print("Make sure it follows the format in storyFiles\\format.txt in order for it to work!")

    if args.command == "analyze":
        checkFile(args.file)
        print()

        levels = parseLevelCheck(args.file)
        levels = int(levels[18:20])
        print(levels)

        enemy = parseEnemyCheck(args.file)
        print(enemy)

        finalboss = parseBossCheck(args.file)
        print(finalboss)

        print()
        print("Story file check complete.")
        print("Time to prepare your party! You can have up to 4 warriors.")
        
        print("Enter char file for first warrior (ie. format.txt):")
        charFileCheck = input()
        args.file = f"finalproject\\charFiles\\{charFileCheck}"
        warrior1 = parseCharCheck(args.file)

        print("Enter char file for second warrior (ie. format.txt):")
        charFileCheck = input()
        args.file = f"finalproject\\charFiles\\{charFileCheck}"
        warrior2 = parseCharCheck(args.file)

        print("Enter char file for third warrior (ie. format.txt):")
        charFileCheck = input()
        args.file = f"finalproject\\charFiles\\{charFileCheck}"
        warrior3 = parseCharCheck(args.file)

        print("Enter char file for fourth warrior (ie. format.txt):")
        charFileCheck = input()
        args.file = f"finalproject\\charFiles\\{charFileCheck}"
        warrior4 = parseCharCheck(args.file)

        print()
        print("These are your warriors:")
        print(warrior1)
        print(warrior2)
        print(warrior3)
        print(warrior4)
        print()
        print("All checks completed.")
        print("Would you like to begin the game? (y/n)")
        answer = input()
        if answer == "y":
            play(warrior1, warrior2, warrior3, warrior4, levels, enemy, finalboss)
        else:
            print("Program cancelled; re-enter everything to begin playing")
        

def checkFile(path):
    try:
        with open(path, encoding="utf-8") as f:
            fileList = f.read()
            print(fileList)
    except FileNotFoundError:
        print(f"Error: {path} not found")
        return ""

if __name__ == "__main__":
    main()