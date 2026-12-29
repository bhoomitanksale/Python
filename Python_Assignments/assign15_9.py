from functools import reduce 

Product = lambda a,b : a*b

def main():
    l = list(map(int, input("enter nos").split()))
    ret = reduce(Product, l)
    print(ret)

if __name__ == "__main__":
    main()