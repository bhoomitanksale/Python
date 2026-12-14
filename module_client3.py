from arithmatic import Addition, Substraction  #when we import arithmatics pyc fil creates in cache
#Sdirect calling 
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
