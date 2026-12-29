odd = lambda no : no if ((no % 2) != 0) else None

def main():
    l = list(map(int, input("Enter list of nos:").split()))
    fdata = list(filter(odd, l))
    print("List of odd nos is:", fdata)

if __name__ == "__main__":
    main()