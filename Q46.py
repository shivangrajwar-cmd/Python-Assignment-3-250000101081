# Q46: Tuple access using positive and negative indexing
def main():
    languages = ("Python", "Java", "C", "C++", "JavaScript")
    print("Tuple:", languages)
    print("Positive indexing:")
    for i in range(len(languages)):
        print("index", i, "=", languages[i])
    print("Negative indexing:")
    for i in range(1, len(languages) + 1):
        print("index -{} =".format(i), languages[-i])


if __name__ == "__main__":
    main()
