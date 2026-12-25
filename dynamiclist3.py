#hotel example
def main():
     data = []

     size = int(input("Enter no. of elements:"))

     print("Enter the elements:")

     for i in  range(size):
          no = int(input())
          data.append(no)

     sum = 0
     for x in data:
       sum = sum + x

     print("Summation is:", sum)

     
if __name__ == "__main__":  #what is ur name 
     main() # main

