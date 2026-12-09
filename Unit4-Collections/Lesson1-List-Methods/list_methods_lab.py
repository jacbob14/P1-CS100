# List Methods Lab
# Write the body of each function. Run the file after each one:
# every test should say PASS.

# ---------- Part 1: Leaderboard ----------

def add_scores(scores, new_scores):
    """Add every score in the list new_scores to the end of scores.
    Change the list; return nothing."""
    # STEP 1: one line. append() would add the whole list as ONE item
    scores.extend(new_scores)


def top_three(scores):
    """Return a NEW list of the 3 highest scores, highest first.
    Do not change scores."""
    # STEP 2: use sorted(), not .sort(), then keep the first 3
    ranked = sorted(scores, reverse = True)
    return ranked[:3]


# ---------- Part 2: Playlist cleanup ----------

def remove_song(playlist, song):
    """Remove the first copy of song.
    Return True if you removed it, False if it was not there. Never crash."""
    # STEP 3: check with in first, then remove()
    if song in playlist:
        playlist.remove(song)
        return True
    return False
    


def remove_all(playlist, song):
    """Remove every copy of song. Return how many you removed."""
    # STEP 4: keep removing while the song is in the list; count each one
    pass


# ---------- Done early ----------

def insert_sorted(sorted_list, item):
    """sorted_list is already low to high. Put item where it belongs."""
    # STEP 5: find the first item >= item, insert() there; none? append()
    pass


# ---------- Tests: don't change anything below ----------

def check(name, got, expected):
    if got == expected:
        print("PASS", name)
    else:
        print("FAIL", name, "| expected", expected, "| got", got)


scores = [72, 95]
add_scores(scores, [88, 61])
check("add_scores", scores, [72, 95, 88, 61])
add_scores(scores, [])
check("add_scores nothing new", scores, [72, 95, 88, 61])

scores = [72, 95, 88, 61, 99]
check("top_three", top_three(scores), [99, 95, 88])
check("top_three leaves scores alone", scores, [72, 95, 88, 61, 99])

playlist = ["Hey", "Wow", "Hey"]
check("remove_song found", remove_song(playlist, "Hey"), True)
check("remove_song list", playlist, ["Wow", "Hey"])
check("remove_song missing", remove_song(playlist, "Ouch"), False)

playlist = ["A", "B", "A", "C", "A"]
check("remove_all count", remove_all(playlist, "A"), 3)
check("remove_all list", playlist, ["B", "C"])
check("remove_all none there", remove_all(playlist, "Z"), 0)

nums = [1, 3, 5, 7, 9]
insert_sorted(nums, 6)
check("done early: middle", nums, [1, 3, 5, 6, 7, 9])
nums = [1, 3]
insert_sorted(nums, 10)
check("done early: end", nums, [1, 3, 10])
nums = []
insert_sorted(nums, 4)
check("done early: empty", nums, [4])
