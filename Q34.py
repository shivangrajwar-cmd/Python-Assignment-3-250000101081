# Q34: Delete an element from a specified index using pop()
def main():
    numbers = [10, 20, 30, 40, 50]
    print("Original list:", numbers)
    try:
        index = int(input("Enter index to remove: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return
    if index < -len(numbers) or index >= len(numbers):
        print("Index out of range.")
        return
    removed = numbers.pop(index)
    print("Removed element:", removed)
    print("Updated list:", numbers)


if __name__ == "__main__":
    main()
