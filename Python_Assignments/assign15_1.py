Squares = lambda no : (no**2)

def main():
    lists = list(map(int, input("Enter no").split()))
    result = list(map(Squares, lists))

    print("Squares of each no is:", result)

if __name__ == "__main__":
    main()

