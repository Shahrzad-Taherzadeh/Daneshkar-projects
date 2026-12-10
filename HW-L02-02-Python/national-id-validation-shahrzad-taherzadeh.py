nationalID = input("Please write your national id: ")
numbers = [2, 3, 4, 5, 6, 7, 8, 8, 9, 10]

if len(nationalID) != 10:
    print("Not Valid")
elif nationalID == nationalID[0] * 10:
    print("Valid")

total = 0 

for i in range(9):
    total += int(nationalID[i]) * (10 - i)

remainder = total % 11

if remainder < 2:
    checkDigit = remainder
else:
    checkDigit = 11 - remainder

if int(nationalID[9]) == checkDigit:
    print("Valid nationsl ID")
else:
    print("Invalid nationsl ID")
