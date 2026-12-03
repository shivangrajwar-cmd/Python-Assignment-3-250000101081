# Q15: Replace a particular word in a sentence
def main():
    sentence = input("Enter a sentence: ")
    old_word = input("Enter the word to replace: ")
    new_word = input("Enter the new word: ")
    print("Updated sentence:", sentence.replace(old_word, new_word))


if __name__ == "__main__":
    main()
