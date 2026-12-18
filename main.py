import os

LINE = "Auto-reply from 噜噜: my human is on vacation and left me in charge; I've read your email by sitting on it, cancelled all meetings, and filed urgent matters under the sofa."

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
