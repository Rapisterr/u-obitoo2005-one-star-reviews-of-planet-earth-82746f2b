#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry 1.

Writes the winning review line to /output/entry.txt (absolute path, as the
grader sandbox requires) and prints it. Stdlib only, no other file I/O.
"""

LINE = "One star. Checked in 4.5 billion years ago and the place still smells of wet dog every time it rains."


def main():
    # Gate self-check: the bounty gate requires 1-159 UTF-8 chars.
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate is 1-159"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Verify what landed on disk is exactly the line we intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read().rstrip("\n") == LINE
    print(LINE)


if __name__ == "__main__":
    main()
