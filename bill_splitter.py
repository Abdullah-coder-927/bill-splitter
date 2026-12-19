
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

PAISA = Decimal("0.01")


# Convert amount into 2 decimal places
def to_money(value):
    return Decimal(value).quantize(
        PAISA, rounding=ROUND_HALF_UP
    )


# Add tip
def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))


# Split equally
def split_equally(total, people):
    if people <= 0:
        raise ValueError("People must be greater than zero")

    paisa = int(total * 100)
    each, leftover = divmod(paisa, people)

    shares = []

    for i in range(people):
        extra = 1 if i < leftover else 0
        shares.append(
            Decimal(each + extra) / 100
        )

    return shares


# Split using fractions
def split_by_fractions(total, fractions):
    parts = [Fraction(f) for f in fractions]

    if sum(parts) != 1:
        raise ValueError("Parts must add up to 1")

    shares = [
        to_money(total * Decimal(p.numerator) /
                 Decimal(p.denominator))
        for p in parts
    ]

    shares[-1] += total - sum(shares)

    return shares


# Main program
bill = Decimal(input("Bill amount (Rs): "))
tip_percent = input("Tip percent (e.g. 10): ")
people = int(input("How many friends? "))

total = add_tip(bill, tip_percent)

print("\nTotal with tip: Rs", total)

shares = split_equally(total, people)

for i, share in enumerate(shares, start=1):
    print(f"Friend {i} pays Rs {share:.2f}")

print("Check: shares add up to Rs", sum(shares))

# Uneven split example
print("\nUneven split example (1/2, 1/3, 1/6):")

uneven = split_by_fractions(
    total, ["1/2", "1/3", "1/6"]
)

for fraction, share in zip(
    ["1/2", "1/3", "1/6"], uneven
):
    print(f"{fraction} -> Rs {share:.2f}")
