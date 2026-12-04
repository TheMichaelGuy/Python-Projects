"""
    printAll.py

    Prints all files separated by a newline
    Will also break on directories with dots and skip files without dots
"""

from sys import argv
from glob import glob
import os

# forces a yes or no answer
def input_validation(input: str):
    input = input.capitalize()
    if input in ["1", "Y", "YES"]:
        return True
    return False

# my function
def function(file: str, in_dir: str, out_dir: str, have_titles: bool = False, title_header: str = ""):

    with open(in_dir + file, "r") as reader:
        if have_titles:
            print(title_header + file + "\n")
        print(reader.read())
        if have_titles:
            print()

# importlib execution
def main(*args):

    in_dir: str = args[0]
    out_dir: str = args[1]
    leng: int = len(args)

    title_header = ""
    have_titles: bool = input_validation(input("Would you like the text to be separated by filenames (Y/n): "))
    if have_titles:
        title_header = input("Enter title header:")

    if leng < 3:
        for img in glob(str(in_dir + '*.*')):
            function(img[len(in_dir):], in_dir, out_dir, have_titles, title_header)
    else:
        i: int = 2
        while i < leng:
            function(args[i], in_dir, out_dir, have_titles, title_header)
            i += 1

# regular execution
if __name__ == "__main__":

    in_dir: str = "input/"
    out_dir: str = "output/"
    current_location : str = os.getcwd()

    argv.pop(0)
    argv.insert(0, current_location + "/" + in_dir)
    out_path : str = current_location + "/" + out_dir

    argv.insert(1, out_path)
    if not os.path.exists(out_path):
        os.makedirs(out_path)

    main(*argv)