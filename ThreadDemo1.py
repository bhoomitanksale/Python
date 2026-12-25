import threading

def main():
    print("Inside main:", threading.get_ident())
    """ every theard get unique no. like adhar to get this we use this fun get_ident
    multitasking when we have to reduce time"""

if __name__ == "__main__":
    main()