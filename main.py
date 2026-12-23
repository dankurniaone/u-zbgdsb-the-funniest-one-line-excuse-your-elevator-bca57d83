import os

LINE = "Sorry, floor 7 calls me at 8:04 every morning, hears my ding, then takes the stairs anyway, so I stopped here to feel wanted."


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    write_entry()
