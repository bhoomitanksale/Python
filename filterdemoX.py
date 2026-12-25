checkeven = lambda no: (no % 2 == 0)  #labda implementation of previous file

def main():
    data = [1,2,3,4,5,6]  #tota; bhaji
    print("Input data :", data)

    #filter la glnara function should always return boolean
    fdata = list(filter(checkeven, data))  #this is inbuilt fun it takes fun and data 
#hya varchya data la pratek data la checkeven la send karaycha and if true it should take in fdata
    print("data after filter", fdata)

if __name__ == "__main__":
    main()