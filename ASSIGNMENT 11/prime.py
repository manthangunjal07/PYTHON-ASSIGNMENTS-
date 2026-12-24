def ChkPrime(No):
    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        print("Prime Number")
    else:
        print("Not Prime Number")


No = int(input("Enter a number: "))
ChkPrime(No)