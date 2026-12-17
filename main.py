"""Delete Prod, Say Please — one polite line after a very bad deploy."""

import os

LINE = (
    "Good news: I finally cleaned up production. "
    "Bad news: by 'cleaned up' I mean deleted the database. "
    "Please hold while I restore last Tuesday. Thank you for your patience."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
