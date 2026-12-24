def Factorial(No):
    Ans = 1
    for i in range(1, No + 1):
        Ans = Ans * i

    print("Factorial is:", Ans)

No = int(input("Enter a number: "))
Factorial(No)