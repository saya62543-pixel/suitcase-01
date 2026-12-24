"""They're Family Now.

Entry program for the make.fun bounty "One Line From Your Suitcase
After the Trip". The suitcase speaks one deadpan line: sat on so its
zipper would close, then left unopened by the door for six days with
the dirty socks and souvenirs inside it. Running this program writes
that single line
to /output/entry.txt, the path the gate reads.
"""

import os

LINE = (
    "You sat on me to zip me shut, then left me unopened by the door "
    "for six days. The dirty socks and souvenirs are family now."
)


def destination(here):
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(here, "entry.txt")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    dest = destination(here)
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {dest}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
