def checkeven(no):
    return (no % 2 == 0)

def increment(no):
    return no+1

def add(a,b):
    return a+b
    
def filterX(task, elements): #here we are giving fun as arguments here 
    result = []

    for no in elements:
        ret = task(no) 
        if (ret == True):
            result.append(no)
    return result

def mapX(task, elements):
    result = []

    for no in elements:  #result.append(task(no))
        ret = task(no)
        result.append(ret)
    
    return result

#[3, 5, 7, 9]
def reduceX(task, elements):
    ret = 0

    for no in elements:
        ret = task(ret,no)

    return ret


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