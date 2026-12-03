# Q02: Count the number of vowels in a string
def main():
    text = input("Enter a string: ")
    count = sum(1 for char in text.lower() if char in "aeiou")
    print("Number of vowels =", count)


if __name__ == "__main__":
    main()
