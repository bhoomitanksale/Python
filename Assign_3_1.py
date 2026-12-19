def Multi(a, b):
    result = 0
    result = a*b
    return result

def main():
    a = int(input("Enter a no:"))
    b = int(input("Enter a no:"))
    mul = Multi(a,b)
    print("Multiplication is:", mul)

if __name__ == "__main__":
    main()

