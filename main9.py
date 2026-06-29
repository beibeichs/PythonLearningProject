# python compound interest calculator
while True:
    principal = float(input("Enter the principle amount:"))
    if principal < 0:
        print("The principle amount can not be less than 0:")
        continue
    rate = float(input("Enter the annual interest rate:"))
    if rate < 0:
        print("The annual interest rate can not be less than 0:")
        continue
    time = int(input("Enter the time in years:"))
    if time < 0:
        print("The time can not be less than 0:")
        continue
    else:
        break
total = principal * pow((1 + rate / 100), time)
print(f"The balance after {time} year/s is ${round(total,2)}")