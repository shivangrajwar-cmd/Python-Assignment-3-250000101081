# Q50: Set union, intersection, difference and symmetric difference
def read_set(prompt):
    return set(input(prompt).replace(",", " ").split())


def main():
    first = read_set("Enter elements of first set: ")
    second = read_set("Enter elements of second set: ")
    print("Set A:", first)
    print("Set B:", second)
    print("Union:", first | second)
    print("Intersection:", first & second)
    print("Difference (A - B):", first - second)
    print("Symmetric difference:", first ^ second)


if __name__ == "__main__":
    main()
