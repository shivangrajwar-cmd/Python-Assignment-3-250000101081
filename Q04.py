# Q04: Reverse a string without built-in reverse functions
def main():
    text = input("Enter a string: ")
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    print("Reversed string =", reversed_text)


if __name__ == "__main__":
    main()
