# Q27: Access first, last and middle elements of a list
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
    print("First element:", numbers[0])
    print("Last element:", numbers[-1])
    print("Middle element:", numbers[len(numbers) // 2])


if __name__ == "__main__":
    main()
