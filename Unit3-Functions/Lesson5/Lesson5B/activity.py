# Mod Bot - Lesson 5B
# Run the file after every step.

# Given for you - do not change these two lines.
ADMINS = ["Owner", "HeadMod"]
TEST_NAMES = ["Sam", "", "Owner"]


# STEP 1 > define kick_user(name, reason)
#          raise ValueError("no name") when name is empty
#          return "Kicked " + name
#          then test it:  print(kick_user("Sam", "spam"))

def kick_user(name, reason):
    if name == "":
        raise ValueError("no name")
    if name in ADMINS:
        raise ValueError("admin")
    return "Kicked " + name


# STEP 2 > raise ValueError("admin") when name is in ADMINS
#          test it:  print(kick_user("Owner", "spam"))
#          EXPECT a red crash. Nothing is catching it yet. Step 3 fixes that.



# STEP 3 > loop over TEST_NAMES and call kick_user inside try / except ValueError as e
for name in TEST_NAMES:
    try:
        print(kick_user(name, "spam"))
    except ValueError as e:
        print("Failed:", e)


# CHECK: three lines, no crash:
#   Kicked Sam
#   Failed: no name
#   Failed: admin

# DONE EARLY: a second caller that counts kicks and stops at the first problem.
def count_kicks_until_error(names, reason):
    count = 0
    for name in names:
        try:
            kick_user(name, reason)
            count += 1
        except ValueError:
            break
    return count