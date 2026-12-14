def Addition(No1, No2):
     result = 0
     result = No1 + No2  # topli
     return result  #give data from topli  this is local variable of fun 

def main():
     val1 = int(input("Enter no1:"))
     val2 = int(input("Enter no2:"))
     sum = Addition(val1, val2)
     print("Addition is :", sum)

#starter : for ex car starter 

if __name__ == "__main__": # if ur name is main calll main 
     main() # this is standard programing lang which we in corporated even is this is not iin the lib
