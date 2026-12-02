"""Entry for make.fun bounty u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.

"The Funniest Thing Your Washing Machine Would Say" — the washing machine's
line, Quality Gate winner (23/25) and pairwise champion:

    You pressed pause to add one sock. One sock. I had to stop the ocean for a sock.

The line is 80 characters (verified by counting the verbatim text), inside the
gate's 1-280 character limit. The program writes it verbatim to entry.txt with
no trailing newline.
"""

import os

LINE = "You pressed pause to add one sock. One sock. I had to stop the ocean for a sock."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
