from functools import reduce
Max = lambda a,b : a if (a>b) else b

def main():
    l = list(map(int, input("enter nos").split()))
    ret = reduce(Max, l)
    print(ret)

if __name__ == "__main__":
    main()