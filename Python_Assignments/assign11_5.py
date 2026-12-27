n = int(input("Enter no"))

temp = n
r = 0

while n > 0:
    d = n % 10
    r = r * 10 + d
    n = n

if temp == r:
    print("Palindrom")
else:
    print("Not a palindrom")