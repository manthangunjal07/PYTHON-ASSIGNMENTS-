Minimum = lambda No1, No2: No1 if No1 < No2 else No2

No1 = int(input("Enter first number: "))
No2 = int(input("Enter second number: "))

print("Minimum:", Minimum(No1, No2))