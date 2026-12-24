def ChkVowel(Char):
    if Char in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")


Char = input("Enter a character: ")
ChkVowel(Char)