import multiprocessing
import time
import os

def SumCube(No):
    Sum = 0

    print("PID is : ", os.getpid())
    for i in range(1, No + 1):
        Sum = Sum + (i**3)    

    return Sum

def main():
    start_time = time.process_time()

    Data = [10000000,20000000,30000000,40000000]
    Result = []

    pobj = multiprocessing.Pool()

    Result = pobj.map(SumCube, Data)

    pobj.close()
    pobj.join()

    end_time = time.perf_counter()

    print(Result)
    print(f"Time required : {end_time - start_time:.4f}")

if __name__ == "__main__":
    main()
