# Lesson 4A - None, False and 0: Gradebook Lookup
# STEP 1 ▸ Run it. Zoe took the quiz and got 0. Why does it say not found?
# STEP 2 ▸ Fix report: check for None with is None.
# STEP 3 ▸ Write is_passing(score): True at 65 or more, else False.

scores = {"Ana": 92, "Ben": 58, "Zoe": 0}


def find_score(scores, name):
    """Return the name's score, or None if they are not listed."""
    if name in scores:
        return scores[name]
    return None


def report(name):
    score = find_score(scores, name)
    if score:
        print(name, score)
    else:
        print(name, "not found")


report("Ana")
report("Zoe")
report("Max")

# CHECK: Ana 92 passing: True / Zoe 0 passing: False / Max not found
# DONE EARLY: write average(scores): None for an empty dict, else the mean.
# print("Average:", average(scores)) and print("Empty:", average({}))
# Expect: Average: 50.0 then Empty: None
