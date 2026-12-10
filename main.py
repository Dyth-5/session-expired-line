import os

TEXT = (
    "Your session has expired — like every good thing in your life so far, "
    "it ended right before you were about to save your work."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
