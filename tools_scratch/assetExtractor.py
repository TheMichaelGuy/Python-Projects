"""
    costumeExtractor.py

    Extracts the costumes from a sprite with their names intact
"""

from zipfile import ZipFile
from json import load
from sys import argv
import glob
from pathlib import Path
from os.path import join

def extract_costumes(project_zip : str, in_dir : str, out_dir : str, use_header : bool):

    with ZipFile(in_dir + project_zip, 'r') as z:
        with z.open('project.json') as f:
            project_data: dict = load(f) # dict[str,list[dict[str,things]]]

            for target in project_data["targets"]:
      
                if use_header:
                    # Get output path and make sure the folder exists
                    output_path: Path = Path(join(out_dir, target["name"]))
                    if not output_path.exists():
                        output_path.mkdir(parents=True, exist_ok=True)

                    # Extract Costumes
                    for i, costume in enumerate(target.get("costumes", [])):
                        # Get name
                        file_name: str = str(i + 1) + "_" + replace_all(costume["name"], ["/", "<", ">", ":", "\"", "\\", "|", "?", "*"], "_") + "." + costume["dataFormat"]
                        # Open zipped file, open destination, and save
                        with z.open(costume["md5ext"]) as src, open(join(output_path, file_name), "wb") as dst:
                            dst.write(src.read())

                    # Extract Sounds
                    for i, sound in enumerate(target.get("sounds", [])):
                        # Get name
                        sound_name: str = str(i + 1) + "_" + replace_all(sound["name"], ["/", "<", ">", ":", "\"", "\\", "|", "?", "*"], "_") + "." + sound["dataFormat"]
                        # Open zipped file, open destination, and save
                        with z.open(sound["md5ext"]) as src, open(join(output_path, sound_name), "wb") as dst:
                            dst.write(src.read())

                else:
                    # Get output path and make sure the folder exists
                    output_path: Path = Path(join(out_dir, target["name"]))
                    if not output_path.exists():
                        output_path.mkdir(parents=True, exist_ok=True)

                    # Extract Costumes
                    for costume in target.get("costumes", []):
                        # Get name
                        file_name: str = replace_all(costume["name"], ["/", "<", ">", ":", "\"", "\\", "|", "?", "*"], "_") + "." + costume["dataFormat"]
                        # Open zipped file, open destination, and save
                        with z.open(costume["md5ext"]) as src, open(join(output_path, file_name), "wb") as dst:
                            dst.write(src.read())

                    # Extract Sounds
                    for sound in target.get("sounds", []):
                        # Get name
                        file_name: str = replace_all(sound["name"], ["/", "<", ">", ":", "\"", "\\", "|", "?", "*"], "_") + "." + sound["dataFormat"]
                        # Open zipped file, open destination, and save
                        with z.open(sound["md5ext"]) as src, open(join(output_path, file_name), "wb") as dst:
                            dst.write(src.read())

def replace_all(text: str, olds: list[str], new: str):
    text2 = text
    for old in olds:
        text2 = text2.replace(old, new)
    return text2

def input_validation(input : str):
    input = input.capitalize()
    if input in ["1", "Y", "YES"]:
        return True
    return False

loopfor : int = len(argv) - 1
if loopfor < 1:
    raise Exception("Enter filenames as additional command line arguments")

# importlib execution
def main(*args):

    in_dir: str = args[0]
    out_dir: str = args[1]
    leng: int = len(args)
    use_header: bool = input_validation(input("Do you want to add numbers to order the sprites? [y/n]:"))

    if leng < 3:
        for img in glob.glob(str(in_dir + '*.sprite3')):
            extract_costumes(img[len(in_dir):], in_dir, out_dir, use_header)
    else:
        i: int = 2
        while i < leng:
            extract_costumes(args[i], in_dir, out_dir, use_header)
            i += 1

# regular execution
if __name__=='__main__':

    in_dir = "input/"
    out_dir = "output/"
    use_header: bool = input_validation(input("Do you want to add numbers to order the sprites? [y/n]:"))

    if loopfor < 1:
        for img in glob.glob(str(in_dir + '*.sprite3')):
            extract_costumes(img[len(in_dir):], in_dir, out_dir, use_header)
    else:
        i : int = 1
        while i < loopfor + 1:
            extract_costumes(argv[i], in_dir, out_dir, use_header)
            i += 1
