import os

LINE = (
    "Quick fix update: one hex code, #0057ff. Three days later: "
    "214 components migrated, a token RFC approved, and the button "
    "has unionized. It still renders beige, but beige is now a "
    "documented decision."
)


def write_entry(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        write_entry(os.path.join(out_dir, "entry.txt"))
    except OSError:
        pass
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_entry(local)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
