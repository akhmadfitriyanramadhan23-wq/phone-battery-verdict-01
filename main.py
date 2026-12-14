import os

# Revision note: "Three percent" opens in the battery's own weary voice;
# the lie, the waiting people, the couch, then "in pajamas" escalate in
# three beats and end on the visual evidence instead of an explanation.
LINE = "Three percent left, and I watched you text 'on my way' to people already there, from the couch, in pajamas."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
