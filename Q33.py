# Q33: Delete an element from a list using remove()
def main():
    numbers = [10, 20, 30, 40, 50]
    print("Original list:", numbers)
    try:
        value = int(input("Enter value to remove: "))
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return
    if value in numbers:
        numbers.remove(value)
        print("Updated list:", numbers)
    else:
        print("Value not found in the list.")


if __name__ == "__main__":
    main()
