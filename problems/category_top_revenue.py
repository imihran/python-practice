# Difficulty: Medium
# Practice
#
# category_top_revenue(lines, k)
#
# lines: a list of order lines. Each line is a tuple
#        (category, product, units, unit_price_cents), where units and
#        unit_price_cents are non-negative ints. A line's revenue, in cents,
#        is units * unit_price_cents.
# k: a positive int (k >= 1).
#
# A product's revenue within a category is the sum of the revenues of all
# lines for that product in that category. The same product name may appear
# in more than one category; it is evaluated separately in each.
#
# For each category, report the products whose revenue belongs to the top k
# distinct revenue values attained by products in that category. Products
# with equal revenue share the same standing, and a shared standing does not
# lower the standing of the next distinct revenue below it. If fewer than k
# distinct revenue values exist in a category, every product in that
# category qualifies.
#
# Return a dict mapping each category to a list of (product, revenue) tuples
# for its qualifying products, where revenue is that product's total in that
# category, in cents. Within each category's list, order by revenue
# descending, then by product name ascending (plain string order).
# A product whose lines all have 0 units still has revenue 0 and is a
# product of its category like any other.
# No lines -> {}.
# Do not change the input list or its tuples.
#
# Example:
#   lines = [("toys", "yo", 1, 300), ("toys", "ball", 2, 250),
#            ("toys", "kite", 5, 100), ("toys", "ball", 1, 500)]
#   k = 2
#   ball = 500 + 500 = 1000, kite = 500, yo = 300
#   -> {"toys": [("ball", 1000), ("kite", 500)]}
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
#
# 2. Exact output shape:
#
# 3. One tiny example per rule (your own shorthand):
#
# 4. What isn't promised:
#
# BEFORE YOU RUN: for every `if` in your code, name the spec line it implements
# -----------------------------------------------------------

def category_top_revenue(lines, k):
    data = {}
    for cat,prod,q,amt in lines: 
        if cat not in data:
            data[cat]=dict()
            if prod not in data[cat]:
                data[cat][prod] = q*amt
            else:
                data[cat][prod] += q*amt
        else:
            if prod not in data[cat]:
                data[cat][prod] = q*amt
            else:
                data[cat][prod] += q*amt 

    for cat,items in data.items():
        data[cat]= sorted(items.items(), key=lambda r: (-r[1],r[0]))

    # print (type(data['toys'][0]))
    output = {}

    for cat, prod in data.items():
        counter = 0
        prev_amt = None
        output[cat]=list()
        for p, amt in prod:
            if(amt!=prev_amt):
                counter+=1
                if (counter==k+1):
                    break
                output[cat].append((p,amt))
            else:
                output[cat].append((p,amt))

            prev_amt = amt


    return output

# ---------------- harness (don't edit) ----------------
import copy
tests = [
    ([], 1, {}),
   
    ([("toys", "ball", 2, 150)], 1, {"toys": [("ball", 300)]}),
    
    ([("toys", "yo", 1, 300), ("toys", "ball", 2, 250), ("toys", "kite", 5, 100), ("toys", "ball", 1, 500)], 2,
     {"toys": [("ball", 1000), ("kite", 500)]}),
    
    
    ([("toys", "kite", 1, 500), ("toys", "ball", 1, 300), ("toys", "yo", 1, 300)], 2,
     {"toys": [("kite", 500), ("ball", 300), ("yo", 300)]}),
    ([("toys", "kite", 1, 500), ("toys", "ball", 1, 300), ("toys", "yo", 1, 300), ("toys", "dart", 1, 100)], 2,
     {"toys": [("kite", 500), ("ball", 300), ("yo", 300)]}),
    ([("books", "atlas", 1, 900), ("books", "comic", 1, 900), ("books", "diary", 1, 400)], 2,
     {"books": [("atlas", 900), ("comic", 900), ("diary", 400)]}),
    ([("books", "atlas", 1, 900), ("books", "comic", 1, 900), ("books", "diary", 1, 400), ("books", "novel", 1, 100)], 2,
     {"books": [("atlas", 900), ("comic", 900), ("diary", 400)]}),
    ( [("books", "atlas", 1, 900), ("books", "diary", 1, 400), ("books", "novel", 1, 100)] , 5,
     {"books": [("atlas", 900), ("diary", 400), ("novel", 100)]}),
    ([("toys", "ball", 1, 100), ("toys", "ball", 1, 100), ("toys", "kite", 1, 150)], 1,
     {"toys": [("ball", 200)]}),
    ([("toys", "ball", 0, 999), ("toys", "kite", 1, 100)], 1,
     {"toys": [("kite", 100)]}),
    ([("toys", "ball", 0, 999), ("toys", "kite", 1, 100)], 2,
     {"toys": [("kite", 100), ("ball", 0)]}),
    ([("toys", "ball", 0, 5), ("books", "atlas", 0, 7)], 1,
     {"toys": [("ball", 0)], "books": [("atlas", 0)]}),
    ([("toys", "zed", 1, 100), ("toys", "amy", 1, 100), ("toys", "bob", 1, 100)], 1,
     {"toys": [("amy", 100), ("bob", 100), ("zed", 100)]}),
    ([("toys", "pro", 1, 100), ("books", "pro", 1, 400), ("toys", "kite", 1, 300)], 1,
     {"toys": [("kite", 300)], "books": [("pro", 400)]}),
    
    ([("toys", "kite", 1, 500), ("books", "novel", 1, 100), ("toys", "ball", 3, 100), ("books", "atlas", 2, 250),
      ("toys", "yo", 1, 300), ("books", "comic", 1, 500), ("toys", "dart", 2, 50)], 2,
     {"toys": [("kite", 500), ("ball", 300), ("yo", 300)], "books": [("atlas", 500), ("comic", 500), ("novel", 100)]}),

]
passed = 0
for i, (ln, k, exp) in enumerate(tests, 1):
    before = copy.deepcopy(ln)
    got = category_top_revenue(ln, k)
    ok = got == exp and ln == before
    passed += ok
    note = "" if ln == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")


# {'toys': [('zed', 100), ('amy', 100), ('bob', 100)]}
# {'toys': [('amy', 100), ('bob', 100), ('zed', 100)]}