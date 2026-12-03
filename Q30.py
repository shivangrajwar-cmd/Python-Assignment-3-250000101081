# Q30: Count even and odd elements in a list
def read_numbers(prompt):
    while True:
        raw = input(prompt).replace(",", " ").split()
        try:
            numbers = [int(item) for item in raw]
        except ValueError:
            print("Invalid input. Please enter integers only.")
            continue
        if not numbers:
            print("Please enter at least one number.")
            continue
        return numbers


def main():
    numbers = read_numbers("Enter list elements separated by spaces: ")
    even = sum(1 for number in numbers if number % 2 == 0)
    odd = len(numbers) - even
    print("Even elements =", even)
    print("Odd elements =", odd)


if __name__ == "__main__":
    main()
