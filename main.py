import os

# Revision note: "Three percent" opens in the battery's own weary voice,
# then the verdict escalates lie -> sofa -> pajamas: the 'on my way' text,
# the people already waiting there, the couch it was sent from, and finally
# the pajamas as visual proof nobody was leaving. Evidence, not explanation.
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
