
def SumEven(no):
    sum = 0
    for i in range(2, no, 2):
        sum = sum + i 
    print("Sum of even:", sum)

def SumOdd(no):
    sum = 0
    for i in range(1, no, 2):
        sum = sum+i
    print("Sum of ood:", sum)

def main():
    SumEven(900000000)
    SumOdd(900000000)

if __name__ == "__main__":
    main()