# Q40: Find common elements between two lists
def read_values(prompt):
    return input(prompt).replace(",", " ").split()


def main():
    first = read_values("Enter elements of first list: ")
    second = read_values("Enter elements of second list: ")
    common = [value for value in first if value in second]
    seen = []
    for value in common:
        if value not in seen:
            seen.append(value)
    print("Common elements:", seen)


if __name__ == "__main__":
    main()
