def word_counter():

    print("\n===== WORD COUNTER =====")

    file_path = input("Enter text file path: ")

    try:

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        words = text.split()
        characters = len(text)
        lines = len(text.splitlines())
        sentences = sum(
            text.count(mark) for mark in ".!?"
        )

        print("\n===== FILE ANALYSIS =====")

        print("Total Words:", len(words))
        print("Total Characters:", characters)
        print("Total Lines:", lines)
        print("Total Sentences:", sentences)

    except FileNotFoundError:
        print("Error: File not found!")

    except PermissionError:
        print("Error: Permission denied!")