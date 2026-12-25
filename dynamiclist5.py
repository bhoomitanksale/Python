#hotel example
def summation(values):
    sum = 0
    for x in values:
            sum = sum + x
     
    return sum

def main():
     data = []

     size = int(input("Enter no. of elements:"))

     print("Enter the elements:")

     for i in  range(size):
          no = int(input())
          data.append(no)

     ans = summation(data)
     print("Summation of element:",ans)
     

     
if __name__ == "__main__":  #what is ur name 
     main() # main

