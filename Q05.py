# Q05: Check whether a string is a palindrome
def main():
    text = input("Enter a string: ").strip()
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    if cleaned == cleaned[::-1]:
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


if __name__ == "__main__":
    main()
