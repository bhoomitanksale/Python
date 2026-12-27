"""def Maximum(a,b):
    if a > b:
        print(a)
    else:
        print(b)"""
# logic for lambda if a > b: return a  else: return b
Maximum = lambda a, b : a if (a > b)  else b
print("The maximum no. is:", Maximum(10, 20))