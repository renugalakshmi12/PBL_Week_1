

n = int(input("Enter a number: "))

if n > 0:
    print("Positive Number")
elif n < 0:
    print("Negative Number")
else:
    print("Zero")

if n % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

total = 0
count = 0
reverse = 0

for i in str(abs(n)):
    digit = int(i)
    total = total + digit
    count = count + 1
    reverse = reverse * 10 + digit

print("Sum of Digits:", total)
print("Number of Digits:", count)
print("Reverse Number:", reverse)

print("Analysis Completed")
print("Thank You")
