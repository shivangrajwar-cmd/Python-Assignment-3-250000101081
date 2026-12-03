# Q36: Reverse a list using the built-in list method
def main():
    raw = input("Enter list elements separated by spaces: ")
    numbers = raw.split()
    print("Original list:", numbers)
    numbers.reverse()
    print("Reversed list:", numbers)


if __name__ == "__main__":
    main()
