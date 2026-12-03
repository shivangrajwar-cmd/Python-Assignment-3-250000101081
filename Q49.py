# Q49: Tuple immutability and creating a modified tuple
def main():
    original = (1, 2, 3)
    print("Original tuple:", original)
    try:
        original[0] = 100
    except TypeError:
        print("Tuples are immutable: cannot change an element.")
    modified = original + (4, 5)
    print("Modified tuple using concatenation:", modified)


if __name__ == "__main__":
    main()
