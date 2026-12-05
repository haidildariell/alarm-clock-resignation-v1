import os

OPENING = "Three years of ringing at 6:15 sharp, silenced by 6:15:09. "
VERDICT = "I accept that my role is ornamental "
CLOSING = "and retire to the yard sale."

PARTS = [OPENING, VERDICT, CLOSING]
TEXT = "".join(PARTS)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
