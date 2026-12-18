import os


LINE = "Auto-reply from Lulu: I'm permanently out of office, asleep on my boss's keyboard, resignation under my paw — consider this inbox closed, meetings cancelled, tuna accepted."


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
