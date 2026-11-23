# Difficulty: Easy  (sliding window, one pass)
#
# Task: max_window_sum(daily, k)
# daily: list of int, one value per day, in date order (e.g. daily signups).
# k: int, window size in days. k >= 1.
# Return the LARGEST sum of any k CONSECUTIVE days, as an int.
# If len(daily) < k, return None.
# Values can be 0 or negative.
# Do not mutate the input.
#
# Hint for the pattern (not the code): when the window moves one day right,
# one day enters and one day leaves.
#
# REQUIREMENTS (fill in before coding)
# 1. Input: what is each argument, and what is each piece? - list of ints, eg daily sign ups. and k is the window size. 
# 2. Output shape: exact type and structure the largest sum of any k consecutive days. output is int 
# 3. One tiny example per rule (shorthand, your own): 
# [1,2] and k =3   -- return None
# [-1,-2] k =1 - example of negative values should return -1
# # 4. Not promised: sorted? duplicates? value ranges? other? not sorted, ther could be duplicates. values can be positive and negative, and 0
#  
#
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# if len(daily)<k return None
# 

def max_window_sum(daily, k):
    if (len(daily)<k):
        return None
 
    l = 0 
    r = k-1
    length = len(daily)-1
    current_sum = sum(daily[l:r+1])
    largest=current_sum 
    while(r < length):
        current_sum = current_sum + daily[r+1] 
        current_sum = current_sum - daily[l]
        largest = max(largest, current_sum)
        r+=1
        l+=1
    
    return largest




# ---------------- test harness (don't edit below) ----------------
import copy
TESTS = [
    (([1, 3, 2, 5, 1], 2), 7),
    (([1, 3, 2, 5, 1], 3), 10),
    (([4, 2, 1], 1), 4),
    (([4, 2, 1], 3), 7),
    (([4, 2], 3), None),
    (([], 1), None),
    (([-5, -1, -3], 2), -4),
    (([0, 0, 0], 2), 0),
    (([2, 1, 1, 1, 9], 2), 10),
]
passed = 0
for i, ((daily, k), exp) in enumerate(TESTS, 1):
    before = copy.deepcopy(daily)
    got = max_window_sum(daily, k)
    ok = got == exp and daily == before
    passed += ok
    note = "" if daily == before else "  (input was mutated)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(TESTS)} passed")