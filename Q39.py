# Q39: Merge two lists into a single list
def read_values(prompt):
    return input(prompt).replace(",", " ").split()


def main():
    first = read_values("Enter elements of first list: ")
    second = read_values("Enter elements of second list: ")
    merged = first + second
    print("Merged list:", merged)


if __name__ == "__main__":
    main()
