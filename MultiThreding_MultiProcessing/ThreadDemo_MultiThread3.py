import time
import threading

def SumEven(No):
    Sum = 0
    print("Even thread started")
    for i in range(2,No,2):
        Sum = Sum + i

    print("Addition of Even : ", Sum)

def SumOdd(No):
    Sum = 0
    print("Odd thread started")
    for i in range(1,No,2):
        Sum = Sum + No

    print("Addition of Odd : ", Sum)

def main():
    print("Main thread Started")

    start_time = time.perf_counter()

    t1 = threading.Thread(target=SumEven, args=(9000000,))
    t2 = threading.Thread(target=SumOdd, args=(9000000,))

    t1.start()
    t2.start()

    t1.join() #
    t2.join() #

    end_time = time.perf_counter()

    print(f"Time Required : {end_time-start_time:.4f}")

    print("Main thread terminated")

if __name__ == "__main__":
    main()