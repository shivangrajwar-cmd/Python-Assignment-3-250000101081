# Q17: Join a list of words into a single string
def main():
    raw = input("Enter words separated by spaces: ")
    words = raw.split()
    joined = " ".join(words)
    print("Joined string:", joined)


if __name__ == "__main__":
    main()
