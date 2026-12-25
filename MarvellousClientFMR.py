from MarvellousTools import *
 #these are helper functions
checkeven = lambda no : (no % 2 == 0)

increment = lambda no : no+1

add = lambda a,b : a+b
    

def main():
    data = [1,2,3,4,5,6,7,8,9]
    print("Input data",data)

    fdata = list(filterX(checkeven, data)) #  Parameters 1st kay kam karaychay  2 te kam kashavar karaychay  for ex: kapde and pishvi
    print("Data after filter", fdata) # 2, 4, 6, 8

    mdata = list(mapX(increment, fdata))
    print("Data after map",mdata) #3, 5, 7, 9

    rdata = reduceX(add, mdata)
    print("Data after reduce:",rdata)

if __name__ == "__main__":
    main()