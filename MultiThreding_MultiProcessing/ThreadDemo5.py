def SumEven(No):
    Sum = 0

    for i in range(2, No, 2):
        Sum = Sum + i

    print("Sum of even numbers : ", Sum)

def SumOdd(No):
    Sum = 0

    for i in range(1, No,2):
        Sum = Sum + i

    print("Sum of Odd numbers : ", Sum)

def main():
    SumEven(20000000)
    SumOdd(20000000)

if __name__ == "__main__":
    main()