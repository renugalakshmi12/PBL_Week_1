
units = int(input("Enter electricity units: "))
bill = 0

if units <= 100:
    bill = units * 1.5

elif units <= 200:
    bill = (100 * 1.5) + (units - 100) * 2.5

else:
    bill = (100 * 1.5) + (100 * 2.5)
    bill = bill + (units - 200) * 4

print("Units Consumed:", units)
print("Electricity Bill: Rs.", bill)

print("Calculation Completed")
print("Bill Generated")
print("Thank You")
print("End of Program")
