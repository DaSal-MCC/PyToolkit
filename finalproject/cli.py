# The main cli for the program. Enter commands in a terminal to begin playing. Use the below
# commands to get started.

#python -m finalproject.cli intro
#python -m finalproject.cli analyze -f finalproject\storyFiles\format.txt

import argparse
import time
import importlib
from functools import partial
# from .storycheck import (parseLevelCheck, parseEnemyCheck, parseBossCheck)
# from .charactercheck import (parseCharCheck)
from .playgame import (play)

def loadFunc(name: str, funcVal: str) -> list:
    """The main importlib function used to call any of the modules from the stats folder."""
    module = importlib.import_module(f"finalproject.stats.{name}")
    return module.parseCheck(funcVal)

warrior1 = []
warrior2 = []
warrior3 = []
warrior4 = []

def build_parser():
    """Creates the subcommands and any arguments to go with them."""
    parser = argparse.ArgumentParser(description="Begin Game Program")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Check if a story file meets the requirements to be played, then runs the program")
    analyze.add_argument("-f", "--file", required=True, help="File from the storyFile folder")
    intro = sub.add_parser("intro", help="Prints the overview of the program")
    checkS = sub.add_parser("checkStory", help="Checks the story file from storyFiles to see if it passes the requirements")
    checkS.add_argument("-f", "--file", required=True, help="File from the storyFile folder")
    checkC = sub.add_parser("checkCharacter", help="Checks the char file from charFiles to see if it passes the requirements")
    checkC.add_argument("-f", "--file", required=True, help="File from the charFile folder")
    return parser

def main():
    """The main function that uses the entered commands to prepare the program. A majority of it uses
    input from the user."""
    args = build_parser().parse_args()

    modCall = partial(loadFunc, funcVal = args.file)

    charCall = partial(loadFunc, name = "charCheck")

    if args.command == "intro":
        print("Welcome to the Custom Python RPG game maker!")
        print()
        time.sleep(2)
        print("Use the following commands to set up and start the rpg:")
        print()
        print("checkStory")
        print("checkCharacter")
        print("analyze")
        time.sleep(2)
        print()
        print("'checkStory' is used to check the file from storyFiles (finalproject\\storyFiles\\[file name])")
        time.sleep(2)
        print()
        print("'checkCharacter' is used to check the file from charFiles (finalproject\\charFiles\\[file name])")
        time.sleep(2)
        print()
        print("'analyze' is used to start the game, first by entering the story file and then the character files.")
        time.sleep(2)
        print()
        print("Start by using the check commands to confirm the files are the correct format.")
        print("If the file's contents aren't displaying, the checks most likely have failed.")
        print("Once you have working files, use analyze with the verified files to start the game!")

    if args.command == "checkStory":
        #print(parseLevelCheck(args.file))
        print(modCall("levelCheck"))
        print()
        #print(parseEnemyCheck(args.file))
        print(modCall("enemyCheck"))
        print()
        #print(parseBossCheck(args.file))
        print(modCall("bossCheck"))
        print()
        print("Check the results. If one or more checks failed, check the file format and try again.")

    if args.command == "checkCharacter":
        #print(parseCharCheck(args.file))
        print(modCall("charCheck"))
        print()
        print("Check the results. If the check failed, check the file format and try again.")

    

    if args.command == "analyze":
        try:
            if checkFile(args.file) == "error":
                return
            print()

            #levels = parseLevelCheck(args.file)
            levels = modCall("levelCheck")
            levels = int(levels[18:20])
            print(levels)

            #enemy = parseEnemyCheck(args.file)
            enemy = modCall("enemyCheck")
            print(enemy)

            #finalboss = parseBossCheck(args.file)
            finalboss = modCall("bossCheck")
            print(finalboss)

            

            print()
            print("Story file check complete.")
            print("Time to prepare your party! You can have up to 4 warriors.")
            
            print("Enter char file for first warrior (ie. format.txt):")
            charFileCheck = input()
            args.file = f"finalproject\\charFiles\\{charFileCheck}"
            #warrior1 = parseCharCheck(args.file)
            warrior1 = charCall(funcVal = args.file)

            print("Enter char file for second warrior (ie. format.txt):")
            charFileCheck = input()
            args.file = f"finalproject\\charFiles\\{charFileCheck}"
            #warrior2 = parseCharCheck(args.file)
            warrior2 = charCall(funcVal = args.file)

            print("Enter char file for third warrior (ie. format.txt):")
            charFileCheck = input()
            args.file = f"finalproject\\charFiles\\{charFileCheck}"
            #warrior3 = parseCharCheck(args.file)
            warrior3 = charCall(funcVal = args.file)

            print("Enter char file for fourth warrior (ie. format.txt):")
            charFileCheck = input()
            args.file = f"finalproject\\charFiles\\{charFileCheck}"
            #warrior4 = parseCharCheck(args.file)
            warrior4 = charCall(funcVal = args.file)

            print()
            print("These are your warriors:")
            print(warrior1)
            print(warrior2)
            print(warrior3)
            print(warrior4)
            print()
        except:
            print("One or more checks failed, or an error occured. Check the files you entered and try again.")
            return
        print("All checks completed.")
        print("Would you like to begin the game? (y/n)")
        answer = input()
        if answer == "y":
            play(warrior1, warrior2, warrior3, warrior4, levels, enemy, finalboss)
        else:
            print("Program cancelled; re-enter everything to begin playing")
        

def checkFile(path: str) -> str:
    """Used to check if an actual file is entered."""
    try:
        with open(path, encoding="utf-8") as f:
            fileList = f.read()
            print(fileList)
    except FileNotFoundError:
        print(f"Error: {path} not found")
        return "error"

if __name__ == "__main__":
    main()