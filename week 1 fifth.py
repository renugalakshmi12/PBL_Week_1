
name = input("Enter employee name: ")
basic = float(input("Enter basic salary: "))

hra = basic * 0.20
da = basic * 0.10
pf = basic * 0.05

gross = basic + hra + da

net = gross - pf

print("\nEmployee Salary Details")
print("Employee Name:", name)
print("Basic Salary:", basic)
print("HRA:", hra)
print("DA:", da)
print("PF Deduction:", pf)
print("Gross Salary:", gross)
print("Net Salary:", net)

print("Salary Calculation Completed")
print("Thank You")
