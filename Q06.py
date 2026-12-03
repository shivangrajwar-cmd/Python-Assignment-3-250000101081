# Q06: Count uppercase and lowercase characters
def main():
    text = input("Enter a string: ")
    upper = sum(1 for char in text if char.isupper())
    lower = sum(1 for char in text if char.islower())
    print("Uppercase characters =", upper)
    print("Lowercase characters =", lower)


if __name__ == "__main__":
    main()
