# --- Assignment Operator (=) ---
# Store the harvest in kg from each of the 5 fields
f1 = 120
f2 = 85
f3 = 150
f4 = 95
f5 = 110

# --- Arithmetic Operators (+, -, *, /) ---
# Calculate total and average harvest
total = f1 + f2 + f3 + f4 + f5
average = total / 5

print(f"\nTotal harvest:  {total} kg")
print(f"Average per field:  {average} kg")

price_per_kg = 15
earnings = total * price_per_kg
print(f"Total earnings:  {earnings} GBP")

# --- Floor Division (//) and Modulus (%) ---
# Pack the harvest into bags of 25 kg each
bags = total // 25
leftover = total % 25

print(f"\nFull bags packed:  {bags}")
print(f"Leftover grain:  {leftover} kg")

# --- Comparison Operators (>, <, ==, >=) ---
# Compare this year's harvest with last year
last_year = 500
print(f"\nBetter than last year?:  {total > last_year}")
print(f"Same as last year?:  {total == last_year}")
print(f"At least as good?:  {total >= last_year}")

# --- Assignment Operators (+=, -=) ---
# A bonus field adds 30 kg to the total
total += 30
print(f"\nAfter bonus crop:  {total}. kg")

total -= 15
print(f"After seed reserve:  {total} kg")

bags = total // 25
print(f"Final bags packed:  {bags}")