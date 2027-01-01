def Divisibility(n):
    if (n % 5) == 0:
        return True
    else:
        return False

def main():
    no = int(input("Enter no"))
    print(Divisibility(no))

if __name__ =="__main__":
    main()