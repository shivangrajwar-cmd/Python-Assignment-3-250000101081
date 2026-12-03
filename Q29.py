# Q29: Sum and average of all elements in a list
def read_numbers(prompt):
    while True:
        raw = input(prompt).replace(",", " ").split()
        try:
            numbers = [float(item) for item in raw]
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue
        if not numbers:
            print("Please enter at least one number.")
            continue
        return numbers


def main():
    numbers = read_numbers("Enter list elements separated by spaces: ")
    total = sum(numbers)
    print("Sum =", total)
    print("Average =", total / len(numbers))


if __name__ == "__main__":
    main()
