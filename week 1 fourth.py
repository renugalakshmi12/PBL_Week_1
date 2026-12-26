
n = int(input("Enter number of items: "))

total = 0

for i in range(1, n + 1):
    print("Item", i)
    price = float(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))
    amount = price * quantity
    total = total + amount

print("Total Amount:", total)

if total >= 5000:
    discount = total * 0.20
elif total >= 3000:
    discount = total * 0.15
elif total >= 1000:
    discount = total * 0.10
else:
    discount = 0

final_bill = total - discount

print("Discount:", discount)
print("Final Bill:", final_bill)
print("Thank You for Shopping!")
