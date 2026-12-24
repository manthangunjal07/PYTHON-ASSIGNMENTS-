def DisplayEven(No):
    for i in range(1, No + 1):
        if i % 2 == 0:
            print(i, end=" ")

No = int(input("Enter a number: "))
DisplayEven(No)