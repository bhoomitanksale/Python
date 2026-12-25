import threading

def Demo():
    print("Inside demo:", threading.get_ident())
def main():
    print("Inside main:", threading.get_ident())
    """ every theard get unique no. like adhar to get this we use this fun get_ident
    multitasking when we have to reduce time"""

    Demo()

if __name__ == "__main__":
    main()

"""Inside main: 23624
Inside demo: 23624 here there is one thread and single threaded"""