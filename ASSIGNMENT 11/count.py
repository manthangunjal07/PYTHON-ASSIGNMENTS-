def CountDigits(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    print("Count of digits:", Count)


No = int(input("Enter a number: "))
CountDigits(No)