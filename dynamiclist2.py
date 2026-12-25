def summation(values):
     print("values from summation fun :", values)

def main():
     data = []

     size = int(input("Enter no. of elements:"))

     print("Enter the elements:")

     for i in  range(size):
          no = int(input())
          data.append(no)

     summation(data)
if __name__ == "__main__":  #what is ur name 
     main() # main