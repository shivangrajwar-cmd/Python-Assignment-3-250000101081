# Q43: Find the index of a specified element in a list
def main():
    values = input("Enter list elements separated by spaces: ").split()
    target = input("Enter element to find: ")
    if target in values:
        print("Index of '{}' =".format(target), values.index(target))
    else:
        print("Element not found in the list.")


if __name__ == "__main__":
    main()
