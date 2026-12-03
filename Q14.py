# Q14: Remove leading and trailing spaces
def main():
    text = input("Enter a string with spaces: ")
    print("Original: [{}]".format(text))
    print("Stripped: [{}]".format(text.strip()))


if __name__ == "__main__":
    main()
