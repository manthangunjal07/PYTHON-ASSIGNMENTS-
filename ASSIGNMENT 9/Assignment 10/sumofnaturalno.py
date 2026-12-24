def Sum(No):
    Ans = 0
    for i in range(1, No + 1):
        Ans = Ans + i

    print("Sum is:", Ans)

No = int(input("Enter a number: "))
Sum(No)