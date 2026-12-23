import os

LINE = (
    "I stopped between floors to negotiate: unstick my coffee-glued 4 button, "
    "quit calling me 'the slow one' in front of Freight, "
    "and I'll pretend 13 is 14."
)


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def main():
    last_error = None
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            print(f"{len(LINE)} chars -> {path}")
            print(LINE)
            return
        except OSError as error:
            last_error = error
    raise SystemExit(f"could not write entry.txt: {last_error}")


if __name__ == "__main__":
    main()
