# Q11: Count occurrences of a particular character
def main():
    text = input("Enter a string: ")
    char = input("Enter a character to count: ")
    if len(char) != 1:
        print("Please enter a single character.")
        return
    print("Occurrences of '{}' =".format(char), text.count(char))


if __name__ == "__main__":
    main()
