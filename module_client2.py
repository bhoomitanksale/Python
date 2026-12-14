import arithmatic as Ar  #when we import arithmatics pyc fil creates in cache
#here alise is give to avaid manual naming.
def main():
     val1 = int(input("Enter no1:"))
     val2 = int(input("Enter no2:"))
     ans = Ar.Addition(val1, val2)
     print("Addition is :", ans)

     ans = Ar.Substraction(val1, val2)
     print("Substraction is :", ans)
     

#starter : for ex car starter 

if __name__ == "__main__": # if ur name is main calll main 
     main() # this is standard programing lang which we in corporated even is this is not iin the lib
