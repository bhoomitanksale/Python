#hotel example
def main():
     data = []

     size = int(input("Enter no. of elements:"))

     print("Enter the elements:")

     for i in  range(size):
          no = int(input())
          data.append(no)

     print("User entered the data:", data)
if __name__ == "__main__":  #what is ur name 
     main() # main

# can we keep blanck element no the we cant use append