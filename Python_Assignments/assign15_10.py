
CountEven = lambda a : a if ((a%2) == 0) else None 

def main():
    l = list(map(int, input("Enter no").split()))
    ret = list(filter(CountEven, l))
    print(len(ret))

if __name__ == "__main__":
    main()