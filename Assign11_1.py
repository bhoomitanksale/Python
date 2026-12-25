no = int(input("Enter a no.:"))

count = 0
for i in range(1, no+1):
    if no % i == 0:
        count = count+1

if  count == 2:
     print("Prime no.")
else:
     print("not prime")
