"""0 -10  free 
11 - 40 1000 
41 - 65 700
60 -....  500"""

age = int(input("Enter ur age:"))

if (age >= 0 and age <= 10):  # only if both conditions are true
    print("Ticket prize is free")
elif (age >= 11 and age <= 40):
    print("Ticket prize is 1000")
elif (age >= 41 and age <= 65):
    print("Ticket prize is 700")
else:
    print("Ticket prize is 500")