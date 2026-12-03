# Q37: Find the second-largest element in a list
def read_numbers(prompt):
    numbers = []
    first = True
    while len(numbers) < 2:
        text = prompt if first else "Enter more numbers: "
        first = False
        raw = input(text).replace(",", " ").split()
        try:
            values = [float(item) for item in raw]
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue
        numbers.extend(values)
        if not numbers:
            print("Please enter at least two numbers.")
    return numbers


def main():
    numbers = read_numbers("Enter list elements separated by spaces: ")
    unique = sorted(set(numbers), reverse=True)
    if len(unique) < 2:
        print("No second-largest value (all values are equal).")
        return
    print("Second-largest =", unique[1])


if __name__ == "__main__":
    main()
