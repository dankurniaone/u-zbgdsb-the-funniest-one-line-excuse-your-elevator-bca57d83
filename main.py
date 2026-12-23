import os
import sys

LINE = "Sorry, I'm holding between 12 and 13 because the man in 12B has taken me one floor down to the gym 186 times, so today his calves can file the complaint."


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
