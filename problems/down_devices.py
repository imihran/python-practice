# EASY — down_devices
#
# You get a list of status events (NOT in time order). Each event is a dict:
#   {"device": "d1", "time": 5, "status": "up"}
# status is always "up" or "down". time is an int; bigger = later.
#
# A device's CURRENT status is the status of its event with the biggest time.
# If a device has two events with the same biggest time, the one that
# appears LATER in the list wins.
# Return a list of the device names whose current status is "down",
# sorted A to Z. No device is down -> [].
# Names are case-sensitive. No events -> [].
# Do not change the input.
# Example: [{"device":"d1","time":1,"status":"down"},
#           {"device":"d1","time":2,"status":"up"}]  -> []
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def down_devices(events):
    status = {}
    for e in events: 
        if e["device"] not in status:
            status[e["device"]]=[e["time"],e["status"]]
        else:
            if e["time"]>=status[e["device"]][0]:
                status[e["device"]]=[e["time"],e["status"]]
        
    # output = []
    # for k,v in status.items():
    #     if v[1]=="down":
    #         output.append(k)
    return sorted ([k for k, v in status.items() if v[1]=="down"])




# ---------------- harness (don't edit) ----------------
import copy
def ev(d, t, s):
    return {"device": d, "time": t, "status": s}

tests = [
    ([], []),
    ([ev("d1", 1, "down")], ["d1"]),
    ([ev("d1", 1, "up")], []),
    ([ev("d1", 1, "down"), ev("d1", 2, "up")], []),
    ([ev("d1", 2, "up"), ev("d1", 1, "down")], []),
    ([ev("d1", 1, "up"), ev("d1", 2, "down")], ["d1"]),
    ([ev("d1", 3, "down"), ev("d1", 1, "up")], ["d1"]),
    ([ev("d1", 5, "up"), ev("d1", 5, "down")], ["d1"]),
    ([ev("d1", 5, "down"), ev("d1", 5, "up")], []),
    ([ev("b", 1, "down"), ev("a", 1, "down"), ev("c", 1, "up")], ["a", "b"]),
    ([ev("B", 1, "down"), ev("a", 1, "down")], ["B", "a"]),
    ([ev("x", 9, "up"), ev("y", 2, "down"), ev("x", 3, "down"), ev("y", 4, "up"), ev("z", 1, "down")], ["z"]),
]
passed = 0
for i, (inp, exp) in enumerate(tests, 1):
    before = copy.deepcopy(inp)
    got = down_devices(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")