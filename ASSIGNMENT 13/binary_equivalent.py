def DisplayBinary(No):
    Ans = bin(No)
    print("Binary Equivalent:", Ans[2:])


No = int(input("Enter a number: "))
DisplayBinary(No)