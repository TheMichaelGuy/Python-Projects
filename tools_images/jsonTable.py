"""
    jsonTable.py

    for dict[str, float] json files
    A script for making tables in a pinch for a presentation
    Use https://latextablegenerator.com instead after converting to a csv with pandas or something
    Maybe I can write a script so that I don't have to use that
"""

from sys import argv
from glob import glob
import os
import json
import pandas as pd
from great_tables import GT # pip install great_tables
from playwright.sync_api import sync_playwright

BRAVE = "/usr/bin/brave-browser"

# forces a yes or no answer
def input_validation(input: str):
    input = input.capitalize()
    if input in ["1", "Y", "YES"]:
        return True
    return False

# my function
def function(file: str, in_dir: str, out_dir: str, left_header: str, right_header: str):
    
    with open(in_dir + file) as reader:
        info: dict[str, int] = json.load(reader)

    df: pd.DataFrame = pd.DataFrame({left_header: [k for k in info.keys()], right_header: [v for v in info.values()]}) \
    .sort_values(by=right_header, axis="index", ascending=False) \
    .round(2)

    num_cols = df.select_dtypes("number").columns.tolist()

    tbl = (
        GT(df)
        #.fmt_number(columns=num_cols, decimals=2, use_seps=False)
        .cols_align("left", columns=[df.columns[0]])
        .cols_align("right", columns=num_cols)
        .opt_table_font(font=["Times New Roman", "Times", "serif"])
        .tab_options(
            table_font_size="13px",
            table_background_color="white",
            column_labels_background_color="white",
            column_labels_font_weight="bold",
            # no vertical or inner horizontal lines
            table_body_vlines_style="none",
            column_labels_vlines_style="none",
            table_body_hlines_style="none",
            # booktabs-style rules: top, under header, bottom
            table_border_top_style="solid",
            table_border_top_width="2px",
            table_border_top_color="black",
            column_labels_border_top_style="solid",
            column_labels_border_top_width="1px",
            column_labels_border_top_color="black",
            column_labels_border_bottom_style="solid",
            column_labels_border_bottom_width="1px",
            column_labels_border_bottom_color="black",
            table_body_border_bottom_style="solid",
            table_body_border_bottom_width="2px",
            table_body_border_bottom_color="black",
            table_border_bottom_style="none",
            data_row_padding="4px",
        )
    )

    try:
        html_output = tbl.as_raw_html() # gives HTML instead, if you don't want to install a browser

        with sync_playwright() as p: # using BRAVE since I don't want Chrome
            browser = p.chromium.launch(executable_path=BRAVE, headless=True)
            page = browser.new_page(device_scale_factor=2)
            page.set_content(html_output)
            page.locator("table").first.screenshot(path=out_dir + file + ".png")
            browser.close()
    except:
        tbl.save(out_dir + file + ".png", scale=2)   # keep scale modest to avoid the memory blowup


# importlib execution
def main(*args):

    in_dir: str = args[0]
    out_dir: str = args[1]
    leng: int = len(args)

    left_header: str = input("Enter left header: ")
    right_header: str = input("Enter right header: ")

    if leng < 3:
        for img in glob(str(in_dir + '*.json*')):
            function(img[len(in_dir):], in_dir, out_dir, left_header, right_header)
    else:
        i: int = 2
        while i < leng:
            function(args[i], in_dir, out_dir, left_header, right_header)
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