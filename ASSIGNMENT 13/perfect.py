def ChkPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No and No > 0:
        print("Perfect Number")
    else:
        print("Not Perfect Number")


No = int(input("Enter a number: "))
ChkPerfect(No)