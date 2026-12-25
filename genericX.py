def addition(no1, no2):
    result = None #local varical (it is crated inside variable) chain and rumal
    result = no1+no2 
    return result

def main():
    ans = addition(10, 20)
    print(ans)

    ans = addition("Bhoomi", "20") # here is u give one type 2nd should also be same coz ur doing addion
    print(ans)

    ans = addition(10.30, 20.40)
    print(ans)




    ans = addition(10, 20)
    print(ans)
if __name__ == "__main__":
    main()