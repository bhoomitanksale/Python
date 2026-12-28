""" def Minimum(a, b):
         if (a < b):
            print(a)
        else:
            print(b)"""
#lambda function
Minimum = lambda a,b : a if (a < b) else b
print(Minimum(20, 10))