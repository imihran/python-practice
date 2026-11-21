# Difficulty: Easy  (string parsing + one dict)
#
# Task: server_errors(lines)
# lines: list of str. Each valid line is "METHOD PATH STATUS",
#   three parts separated by single spaces, e.g. "GET /home 503".
# Return a dict: path -> number of lines for that path whose STATUS is 500-599.
# Skip a line if it does not split into exactly 3 parts.
# Skip a line if STATUS is not all digits.
# Paths with no 5xx lines do not appear. Paths are case-sensitive.
# Do not mutate the input. Empty list -> {}.
#
# REQUIREMENTS (fill in before coding)
# 1. Input: what is each argument, and what is each piece of a line? - inputs are list of strings. each string has space as the devidder between method, path and status  
# 2. Output shape: exact type and structure output is a dict  path , number of times it appears 
# 3. One tiny example per rule (shorthand, your own):
#  GET /home 503 -- > /home: 1 
#  GET /home503 -- > skipts this line 
#  GET /home 50b -- > skip this line 
#  GET /home 403  --> does not appear 
# 4. Not promised: sorted? duplicates? case? value ranges? other? not sorted, might have duplicates. method can be duplicate 
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
#  need if  to check if the string is 3 parts 
#  need if to check if status is all digits --> another if to check if the status is in 500-599


def server_errors(lines):
    output ={}
    for l in lines: 
        log = l.split()
        if (len(log)==3):
            if (log[2].isdigit()):
                if(int(log[2])>=500 and int(log[2])<600):
                    if (log[1] not in output):
                        output[log[1]] = 1
                    else: 
                        output[log[1]] = output[log[1]] +1



    
    return output


# ---------------- test harness (don't edit below) ----------------
import copy
TESTS = [
    (["GET /home 503", "GET /home 200", "POST /pay 500", "GET /home 502"],
     {"/home": 2, "/pay": 1}),
    (["GET /a 404", "GET /a 200"], {}),
    (["GET /a 599", "GET /a 600", "GET /a 499"], {"/a": 1}),
    (["GET /a", "GET /a 500 extra", "GET /a 500"], {"/a": 1}),
    (["GET /a abc", "GET /a 5x0", "GET /a 501"], {"/a": 1}),
    ([], {}),
    (["GET /Home 500", "GET /home 500"], {"/Home": 1, "/home": 1}),
    (["DELETE /x 500", "PATCH /x 503"], {"/x": 2}),
]
passed = 0
for i, (inp, exp) in enumerate(TESTS, 1):
    before = copy.deepcopy(inp)
    got = server_errors(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was mutated)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(TESTS)} passed")