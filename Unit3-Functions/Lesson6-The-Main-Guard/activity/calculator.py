def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


# Define per_person(total, people) outside the main guard.
# It should return the equal share. All tests use a positive headcount.
def per_person(total, people):
    return total / people


# These tests are in the wrong place. Fix them without hiding the functions.
if __name__ == "__main__":
    print("Test add:", add(4, 5))
    print("Test multiply:", multiply(3, 4))
    print("Test per_person:", per_person(36, 3))
    print("Test per_person (10 / 4):", per_person(10, 4))
