no = int(input("Enter digits:"))

count = 0
while no > 0:
    n = no % 10
    count = count + n

print("Sum is:", count)
