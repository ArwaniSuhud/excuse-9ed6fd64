import os

LINE = (
    "Sorry I'm late — the crossing guard made us all hold hands, "
    "and my partner was a man carrying an open bowl of soup."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
