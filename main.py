#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke.

Writes one single-line joke (at most 240 characters) about robots quietly
taking over everyday life. The line goes to /output/entry.txt, exactly one
line, no trailing newline.
"""

import os

LINE = "The vacuum now schedules its own breaks, the kettle critiques my tea, and the toaster filed a formal complaint - the robots didn't take over, they just got tired of waiting."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
