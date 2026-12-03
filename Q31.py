# Q31: Insert an element at a specified position in a list
def main():
    numbers = [10, 20, 30, 40]
    print("Original list:", numbers)
    try:
        value = int(input("Enter value to insert: "))
        index = int(input("Enter index position: "))
    except ValueError:
        print("Invalid input. Please enter integers.")
        return
    if index < 0 or index > len(numbers):
        print("Index out of range.")
        return
    numbers.insert(index, value)
    print("Updated list:", numbers)


if __name__ == "__main__":
    main()
