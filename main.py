import os

ENTRY = 'Brown butter in a hot pan, fry eggs until the edges turn lacy, spoon it all over warm rice — tastes like a bistro, costs like breakfast.'

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
