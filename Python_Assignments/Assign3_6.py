import sys
def main():
    name = input("Enter name:")
    age = int(input("Enter ur age:"))

    print("Tye of name is:", type(name))
    print("Memory address of name is", id(name))
    print("Size of the name variable:", sys.getsizeof(name))

    print("Tye of name is:", type(name))
    print("Memory address of name is", id(name))
    print("Size of the name variable:", sys.getsizeof(name))

if __name__ == "__main__":
    main()