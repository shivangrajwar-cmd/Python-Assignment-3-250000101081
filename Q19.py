# Q19: Count the frequency of each character in a string
def main():
    text = input("Enter a string: ")
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1
    for char, count in frequency.items():
        print(repr(char), ":", count)


if __name__ == "__main__":
    main()
