def checkeven(no):
    if (no % 2 == 0):
        return True
    else:
        return False

result = checkeven(11)

if(result == True):
    print("even")
else:
    print("odd")