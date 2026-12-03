# Q38: Remove duplicate elements from a list
def read_values(prompt):
    while True:
        values = input(prompt).replace(",", " ").split()
        if values:
            return values
        print("Please enter at least one value.")


def main():
    values = read_values("Enter list elements separated by spaces: ")
    unique = []
    for value in values:
        if value not in unique:
            unique.append(value)
    print("List without duplicates:", unique)


if __name__ == "__main__":
    main()
