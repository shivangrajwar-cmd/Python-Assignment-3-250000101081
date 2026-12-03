# Q13: Check whether a string starts and ends with a particular character
def main():
    text = input("Enter a string: ")
    char = input("Enter a character: ")
    if len(char) != 1:
        print("Please enter a single character.")
        return
    print("Starts with '{}': {}".format(char, text.startswith(char)))
    print("Ends with '{}': {}".format(char, text.endswith(char)))


if __name__ == "__main__":
    main()
