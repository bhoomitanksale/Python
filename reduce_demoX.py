from functools import reduce

checkeven = lambda no : (no % 2 == 0)

increment = lambda no: (no+1)# this is for map
   

#u should provide 2 parameters  we will return 1 ans  in reduce
"""  what it internaly it do
for ex add  we have 3, 2, 1     we will give 0, 3 it will add and give 3, the again 3, 2 the 5,  and 5, 1 gives 6"""

add = lambda a, b : (a+b)


def main():
    data = [1,2,3,4,5,6]  #tota; bhaji
    print("Input data :", data)

    #filter la glnara function should always return boolean
    fdata = list(filter(checkeven, data))  #this is inbuilt fun it takes fun and data 
#hya varchya data la pratek data la checkeven la send karaycha and if true it should take in fdata
    print("data after filter", fdata)

    mdata = list(map(increment, fdata))
    print("data after map:", mdata)

    rdata = reduce(add, mdata) # directly we cannot take we need to impot it from module funtools
    print("Data after reduce:", rdata)

if __name__ == "__main__":  #__name__ is a dunder variable
    main()