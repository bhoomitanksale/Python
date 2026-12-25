def checkeven(no):
    return (no % 2 == 0)

def increment(no):
    return no+1
    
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


def main():
    data = [1,2,3,4,5,6]
    print("Input data",data)

    fdata = list(filterX(checkeven, data)) #  Parameters 1st kay kam karaychay  2 te kam kashavar karaychay  for ex: kapde and pishvi
    print("Data after filter", fdata)

    mdata = list(mapX(increment, fdata))
    print("Data after map",mdata)

if __name__ == "__main__":
    main()