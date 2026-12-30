"""
    nameToNumber.py

    Lazier script to name a bunch of files numbers
    This will break on directories with "." and files without "."
"""

from sys import argv
from glob import glob
import os

# my function
def function(file: str, in_dir: str, out_dir: str, number: int):
    with open(in_dir + file, "rb") as input:
        with open(out_dir + str(number) + os.path.splitext(os.path.basename(file))[1], "wb") as output:
            output.write(input.read())

# importlib execution
def main(*args):

    in_dir: str = args[0]
    out_dir: str = args[1]
    leng: int = len(args)

    if leng < 3:
        
        for i, img in enumerate(glob(str(in_dir + "*.*"))):
            function(img[len(in_dir):], in_dir, out_dir, i + 1)
    else:
        i: int = 2
        while i < leng:
            function(args[i], in_dir, out_dir, i - 1)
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