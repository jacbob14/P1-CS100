# Import calculator.py (without the extension).
# Use its multiply function for 3 items at 12 each.
# Print the total as "Checkout total:".
# Then print the equal share for 3 people as "Each person:".
import calculator


total = calculator.multiply(3, 12)
print("Checkout total:", total)
print("Each person:", calculator.per_person(total, 3))
