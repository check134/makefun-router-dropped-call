LINE = "Sorry — I dropped your call for the fridge. It's been buffering a grocery list since Tuesday, and on my QoS list, cold milk outranks your feelings."


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
