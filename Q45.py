# Q45: Demonstrate append(), extend() and insert()
def main():
    numbers = [1, 2, 3]
    print("Original:", numbers)
    numbers.append(4)
    print("After append(4):", numbers)
    numbers.extend([5, 6])
    print("After extend([5, 6]):", numbers)
    numbers.insert(0, 0)
    print("After insert(0, 0):", numbers)


if __name__ == "__main__":
    main()
