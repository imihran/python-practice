# Task: top_customer_per_region(orders)
# orders is a list of (customer_id, region, amount) tuples. amount is a float.
# Return a dict mapping each region to the customer_id with the highest TOTAL amount in that region.
# A customer's total in a region is the sum of all their amounts in that region.
# If two customers tie on total in a region, pick the customer_id that comes first alphabetically.
# Ignore orders where amount is negative.
# Regions with no valid orders do not appear. Do not mutate the input. Empty input returns {}.

def top_customer_per_region(orders):
    # your code here
    new_dict = {}
    regions = ("west","east","north","south")

    for o in orders:
        if(len(o)==3):
            if (o[2]>0):
                if (o[1] in regions):
                    if ( (o[0],o[1]) not in new_dict): 
                        new_dict[(o[0],o[1])] = o[2]
                    else: 
                        new_dict[(o[0],o[1])] = new_dict[(o[0],o[1])] + o[2]

    
    best = {}
    for k,v in new_dict.items():
        tracker = k
        if (k[1] not in best):
            best[k[1]]= (k[0],v)
        else:
            if (best[k[1]][1]<v):
                best[k[1]]= (k[0],v)
            else:
                if (best[k[1]][1]==v):
                    if (k[0]<best[k[1]][0]):
                        best[k[1]]= (k[0],v)
                    pass

    output ={}
    
    for k ,v in best.items(): 
        if (k not in output):
            output[k]=v[0]

    return output
        

# ---- tests: run this file, don't edit below ----
import copy
tests = [
    ([("c1","west",10.0), ("c2","west",15.0), ("c1","west",8.0), ("c3","east",5.0)],
     {"west": "c1", "east": "c3"}),
    
    ([("bo","north",5.0), ("al","north",5.0)], {"north": "al"}),
    
    ([("c1","south",-20.0), ("c2","south",3.0)], {"south": "c2"}),
    ([("c1","south",-20.0)], {}),
    ([], {}),
    ([("z","west",1.0), ("a","east",2.0), ("z","east",3.0)], {"west": "z", "east": "z"}),
]
passed = 0
for i, (inp, expected) in enumerate(tests, 1):
    before = copy.deepcopy(inp)
    got = top_customer_per_region(inp)
    ok = got == expected and inp == before
    passed += ok
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got}  expected={expected}" + ("" if inp == before else "  (input was mutated)"))
print(f"{passed}/{len(tests)} passed") 



# REQUIREMENTS (fill in before coding)
# 1. Input: what is each argument, and what is each piece of a tuple?
#  list of tuples . string customer_id, string region, float amount. 
# 2. Output shape: exact type and structure (dict of region -> customer_id?)
#  dict . example {"west": "cust_id"}  each region should only show the customer with the higest amount for that region. 
# 3. One tiny example per rule:
#    - sum per customer per region:
#  ("c1","west",10.0), ("c1","west",8.0) --->  {"c1":}
#    - highest total wins:
#    - tie -> alphabetical customer_id: - [("bo","north",5.0), ("al","north",5.0)], {"north": "al"}
#    - ignore negative amounts: -- [("c1","south",-20.0), ("c2","south",3.0)], {"south": "c2"}
#    - region with no valid orders does not appear: -- [("c1","south",-20.0)], {}
#    - empty input: - empy input should return {} -  ([], {}),
# 4. Not promised: sorted? duplicates? case? zero amounts? other?
#  not sorted, can have duplicates, can have negative anmounts. 