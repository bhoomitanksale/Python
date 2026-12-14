def Addition(No1, No2):
     result = 0
     result = No1 + No2  # topli
     return result  #give data from topli  this is local variable of fun 

def Substraction(No1, No2):
     result = 0
     result = No1 - No2  # topli
     return result

def main():
     val1 = int(input("Enter no1:"))
     val2 = int(input("Enter no2:"))
     ans = Addition(val1, val2)
     print("Addition is :", ans)

     ans = Substraction(val1, val2)
     print("Substraction is :", ans)
     

#starter : for ex car starter 

if __name__ == "__main__": # if ur name is main calll main 
     main() # this is standard programing lang which we in corporated even is this is not iin the lib
