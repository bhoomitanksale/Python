def ChkEven(no):
    if (no % 2) == 0:
        print("Even Number ..")
    else:
        print("Odd Number....")

def main():
    n = int(input("Enter no to check"))
    ChkEven(n)

if __name__ == "__main__":
    main()