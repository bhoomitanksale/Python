Div = lambda a,b : a if ((a%3)==0 and (a%5)==0) else b

def main():
    l = list((input("enter nos").split()))
    ret = [] 
    ret = filter(Div, l)
    print(ret)

if __name__ == "__main__":
    main()