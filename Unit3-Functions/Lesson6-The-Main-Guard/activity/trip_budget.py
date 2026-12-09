import calculator


total = calculator.multiply(4, 25)
print("Trip total:", total)
# Print the equal share for 4 people using the same helper.
print("Each person:", calculator.per_person(total, 4))
