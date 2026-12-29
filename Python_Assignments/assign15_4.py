from functools import reduce
Add = lambda a,b : a+b

def main():
    l = list(map(int, input("enter list of nos").split()))
    ret = reduce(Add, l)
    print(ret)

if __name__ == "__main__":
    main()