def Simple():
    name = input("Enter name:").strip()
    count = len(name.replace(" ", ""))
    print("length of name is ", count)

def WithLoop():
    name = input("Enter name")
    count = 0
    for i in name:
        if i != " ":
            count+=1
    print("Count is", count)

def main():
    print("Counting char with simple stipe and replace fun")
    Simple()

    print("Counting char using loop")
    WithLoop()

if __name__ == "__main__":
    main()