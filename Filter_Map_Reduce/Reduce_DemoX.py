#Filter Map Reduce

from functools import reduce

CheckEven = lambda No: (No % 2 == 0)

Increment = lambda No: No + 1

Addition = lambda A,B: A + B

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data : ", Data)

    FData = list(filter(CheckEven, Data))       

    print("Data after filter : ", FData)        

    MData = list(map(Increment, FData))

    print("Data After Map : ", MData)

    RDAta = reduce(Addition, MData)         #Error without import fucktools

    print("Data after reduce : ", RDAta)

if __name__ == "__main__":
    main()