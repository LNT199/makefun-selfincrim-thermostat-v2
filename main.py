import os

LINE = "Bug: My wife said the thermostat was broken, so I set it to 90° to prove her wrong. She conceded from her sister's house."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
