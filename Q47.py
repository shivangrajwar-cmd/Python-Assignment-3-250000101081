# Q47: Count occurrences of an element in a tuple using count()
def main():
    values = tuple(input("Enter tuple elements separated by spaces: ").split())
    target = input("Enter element to count: ")
    print("Tuple:", values)
    print("Occurrences of '{}' =".format(target), values.count(target))


if __name__ == "__main__":
    main()
