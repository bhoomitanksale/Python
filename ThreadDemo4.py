import threading

def Demo():
    print("Inside demo:", threading.get_ident())

def Hello():
    print("Inside Hello:", threading.get_ident())

def main():
    print("Inside main:", threading.get_ident())
    """ every theard get unique no. like adhar to get this we use this fun get_ident
    multitasking when we have to reduce time"""

    t1 = threading.Thread(target=Demo)  #here it is gonna call demo indirectly
    t2 = threading.Thread(target=Hello)  #call back function

    t1.start()
    t2.start()

if __name__ == "__main__":
    main()

