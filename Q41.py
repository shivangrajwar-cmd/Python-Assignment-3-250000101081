# Q41: Demonstrate list slicing with different index ranges
def main():
    numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("List:", numbers)
    print("numbers[2:6] =", numbers[2:6])
    print("numbers[:5] =", numbers[:5])
    print("numbers[5:] =", numbers[5:])
    print("numbers[::2] =", numbers[::2])
    print("numbers[::-1] =", numbers[::-1])


if __name__ == "__main__":
    main()
