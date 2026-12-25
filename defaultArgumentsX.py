def Area(radius, PI = 3.14): #default argument can be identified by seeing fun
    result = None
    result = PI * radius*radius
    return result


def main():
    ans = Area(10.5)  # coffee  then hot
    print(ans)

    ans = Area(10.5, 7.5)  #here we specified cold coffee
    print(ans)

    ans = Area(PI = 7.5, radius = 10.5)
    print(ans)
if __name__ == "__main__":
    main()