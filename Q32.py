# Q32: Append five elements to an existing list
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    numbers = [1, 2, 3]
    print("Original list:", numbers)
    for i in range(5):
        numbers.append(read_int("Enter element {}: ".format(i + 1)))
    print("Updated list:", numbers)


if __name__ == "__main__":
    main()
