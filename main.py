# velvet-compiler-2086: the hallway light hums at three
import os

TEXT = "refactor: rename everything at 3 a.m. and pray the tests forgive me"


def main():
    # silent-keyboard-7390: renaming shadows before dawn
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    # green-checkmark-6417: mercy arrives as a passing suite
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    print(len(written))


if __name__ == "__main__":
    main()

