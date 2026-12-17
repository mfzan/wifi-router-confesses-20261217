import os

# Twist: not a glitch, a grudge — timed revenge for 400 nights behind the TV.
LINE = "I don't die randomly — I wait until your movie's final scene, because 400 nights you left me blinking behind the TV, unthanked, cooking in my own heat."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
