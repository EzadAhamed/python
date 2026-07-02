from collections import Counter

filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        text = file.read()

    words = text.split()
    lines = text.splitlines()
    chars = len(text)

    word_count = len(words)
    line_count = len(lines)

    freq = Counter(words)

    print("Words:", word_count)
    print("Lines:", line_count)
    print("Characters:", chars)

    print("\nTop 5 Words:")
    for word, count in freq.most_common(5):
        print(word, ":", count)

except FileNotFoundError:
    print("File not found!")