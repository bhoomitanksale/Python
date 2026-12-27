import time
import multiprocessing

def SumCube(no):
    sum = 0
    for i in range(1,no+1):
        sum = sum + (i ** 3)
    return sum

def main():
    start_time = time.perf_counter()
    data = [10000000, 20000000, 30000000, 40000000]
    result = []

    pobj = multiprocessing.Pool() #taki jyat saglya process ahet
    result = pobj.map(SumCube, data)
    
    pobj.close()
    pobj.join()  # stop till every process ends

    end_time = time.perf_counter()

    print(result)
    print(f"Time required {end_time-start_time:.4f}")

if __name__ == "__main__":
    main()