# Q16: Split a sentence into individual words
def main():
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    print("Words:", words)
    print("Number of words =", len(words))


if __name__ == "__main__":
    main()
