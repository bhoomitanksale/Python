StringLen = lambda a,b : a if (a > b) else b

def main():
    l = list(map(str, input("enter words").split()))
    ret = filter(StringLen, l)
    print("Words with more than 5 alpha:", ret)

if __name__ == "__main__":
    main()