# EASY — customer_spend (nested data)
#
# You get a list of orders. Each order is a dict:
#   {"customer": "ann",
#    "items": [{"sku": "a1", "qty": 2, "price": 3.50},
#              {"sku": "b7", "qty": 1, "price": 10.00}]}
#
# Return a dict: customer name -> total amount that customer spent
# across ALL of their orders. An item's amount is qty * price.
# Round each customer's total to 2 decimals.
# A customer can place more than one order. Names are case-sensitive.
# Example: [{"customer": "ann", "items": [{"sku": "a1", "qty": 2, "price": 3.5}]}] -> {"ann": 7.0}
# An order with an empty "items" list still counts: that customer
# appears in the result (with 0 if they have nothing else).
# No orders -> {}.
# Do not change the input.
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def customer_spend(orders):
    # if len(orders)==0:
    #     return {}
    output = {}
    for o in orders:
        cust = o["customer"]
        total = 0

        if (len(o["items"])!=0):
            for i in o["items"]:
                total += i["qty"] * i["price"]
            
        if cust not in output: 
            output[cust]=total 
        else: 
            output[cust]+=total


    for k , v in output.items():
        output[k]= round(v,2)
    
    return output
    



# ---------------- harness (don't edit) ----------------
import copy
tests = [
    #  ([], {}),
   
    # ( [{"customer": "ann", "items": [{"sku": "a1", "qty": 2, "price": 3.5}]}],
     
     
    #  {"ann": 7.0}),
  
    # ([{"customer": "ann", "items": [{"sku": "a1", "qty": 2, "price": 3.5},
    #                                 {"sku": "b7", "qty": 1, "price": 10.0}]}],
    #  {"ann": 17.0}),
  
    # ([{"customer": "ann", "items": [{"sku": "a1", "qty": 1, "price": 4.0}]},
    #   {"customer": "bob", "items": [{"sku": "c3", "qty": 3, "price": 2.0}]},
    #   {"customer": "ann", "items": [{"sku": "d4", "qty": 2, "price": 1.25}]}],
    #  {"ann": 6.5, "bob": 6.0}),

    # ([{"customer": "cy", "items": []}], {"cy": 0}),

    # ([{"customer": "cy", "items": []},
    #   {"customer": "cy", "items": [{"sku": "x", "qty": 1, "price": 9.99}]}],
    #  {"cy": 9.99}),
    # ([{"customer": "dee", "items": [{"sku": "p", "qty": 3, "price": 0.1}]}],
    #  {"dee": 0.3}),
    # ([{"customer": "Ann", "items": [{"sku": "a", "qty": 1, "price": 1.0}]},
    #   {"customer": "ann", "items": [{"sku": "a", "qty": 1, "price": 2.0}]}],
    #  {"Ann": 1.0, "ann": 2.0}),
    # ([{"customer": "eve", "items": [{"sku": "q", "qty": 0, "price": 50.0},
    #                                 {"sku": "r", "qty": 2, "price": 0.005}]}],
    #  {"eve": 0.01}),

    ([{"customer": "fay", "items": [{"sku": "x", "qty": 1, "price": 0.1}]},
      {"customer": "fay", "items": [{"sku": "y", "qty": 1, "price": 0.2}]}],
     {"fay": 0.3}),
    
    ([{"customer": "gus", "items": [{"sku": "x", "qty": 1, "price": 0.004},
                                    {"sku": "y", "qty": 1, "price": 0.004}]}],
     {"gus": 0.01}),
]
passed = 0
for i, (inp, exp) in enumerate(tests, 1):
    before = copy.deepcopy(inp)
    got = customer_spend(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got}  expected={exp}{note}")
print(f"{passed}/{len(tests)} passed")