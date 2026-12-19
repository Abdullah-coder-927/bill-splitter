
from decimal import Decimal

# E1: Predict and check
print(7 / 2)
print(7 // 2)
print(-7 // 2)
print(7 % 3)
print(divmod(17, 5))
print(2 ** 100)

# E2: Float problem
shares = [round(100 / 3, 2) for i in range(3)]
print("Float shares:", shares)
print("Total:", sum(shares))

# E3: 16% tax before 10% tip
bill = Decimal("1000")
tax = bill * Decimal("0.16")
after_tax = bill + tax
tip = after_tax * Decimal("0.10")
total = after_tax + tip

print("Final amount:", total)

# E4: Decimal comparison
print(Decimal(0.1))
print(Decimal("0.1"))
