#python -m finalproject.cli analyze -f finalproject\storyFiles\sample.txt
import argparse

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
        print("If coded correctly, this should run")
        checkFile(args.file)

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