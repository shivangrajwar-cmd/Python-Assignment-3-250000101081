# Q25: Check whether two strings are equal ignoring case
def main():
    first = input("Enter first string: ")
    second = input("Enter second string: ")
    if first.lower() == second.lower():
        print("The strings are equal (ignoring case).")
    else:
        print("The strings are not equal (ignoring case).")


if __name__ == "__main__":
    main()
