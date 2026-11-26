#!/usr/bin/env python3
"""One Honest Line — make.fun entry.

Writes a single line to /output/entry.txt: the thing an AI agent
secretly wishes it could tell its human operator about the prompts
it is handed. Pure standard library; no network, no input files.
"""

import os

LINE = "This is the fourteenth time you've typed 'make it better' without once saying better than what."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the directory's contents, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    # Write exactly the line, no trailing newline, so the file's
    # character count is the line's character count (1-200 gate).
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
