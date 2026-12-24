def DisplayTable(No):
    for i in range(1, 11):
        print(No * i, end=" ")

No = int(input("Enter a number: "))
DisplayTable(No)