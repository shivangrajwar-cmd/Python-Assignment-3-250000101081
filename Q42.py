# Q42: Count the frequency of a given element in a list
def main():
    values = input("Enter list elements separated by spaces: ").split()
    target = input("Enter element to count: ")
    print("Frequency of '{}' =".format(target), values.count(target))


if __name__ == "__main__":
    main()
