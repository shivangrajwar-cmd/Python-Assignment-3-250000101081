# Q18: Find the longest word in a sentence
def main():
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    if not words:
        print("No words found.")
        return
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))


if __name__ == "__main__":
    main()
