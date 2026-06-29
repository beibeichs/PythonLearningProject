numPad = ((1, 2, 3), (4, 5, 6), (7, 8, 9), ("*", 0, "#"))
phoneNumbers = []

for numList in numPad:
    for num in numList:
        print(num, end=" ")
    print()

while True:
    phoneNumber = input("Enter the phone number, q to quit:")
    if phoneNumber.lower() == "q":
        break
    else:
        phoneNumbers.append(int(phoneNumber))

for phoneNumber in phoneNumbers:
    print(phoneNumber)
# SB行为
