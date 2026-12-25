import marvellouslist

def main():
     data = []

     size = int(input("Enter no. of elements:"))

     print("Enter the elements:")

     for i in  range(size):
          no = int(input())
          data.append(no)

     ans = marvellouslist.summation(data)
     print("Summation of element:",ans)
     

     
if __name__ == "__main__":  #what is ur name 
     main() # main

