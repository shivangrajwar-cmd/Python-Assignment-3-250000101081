# Q44: copy() vs direct assignment
def main():
    original = [1, 2, 3]
    assigned = original
    copied = original.copy()
    assigned.append(4)
    copied.append(5)
    print("Original:", original)
    print("Assigned (same object):", assigned)
    print("Copied (separate object):", copied)
    print("original is assigned:", original is assigned)
    print("original is copied:", original is copied)


if __name__ == "__main__":
    main()
