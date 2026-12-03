# Q12: First and last occurrence of a character using string methods
def main():
    text = input("Enter a string: ")
    char = input("Enter a character: ")
    if len(char) != 1:
        print("Please enter a single character.")
        return
    first = text.find(char)
    last = text.rfind(char)
    if first == -1:
        print("Character not found.")
    else:
        print("First occurrence at index", first)
        print("Last occurrence at index", last)


if __name__ == "__main__":
    main()
