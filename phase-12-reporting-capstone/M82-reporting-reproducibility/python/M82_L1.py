import csv
from math import isclose
with open("data/M82_L1.csv") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 2 and {r["arm"] for r in rows} == {"program", "control"}
assert all(0 <= int(r["improved"]) <= int(r["n"]) == 6 for r in rows)
rates = {r["arm"]: int(r["improved"]) / int(r["n"]) for r in rows}
assert rates["program"] == .5 and isclose(rates["control"], 1/6)
difference=rates["program"]-rates["control"]
assert isclose(difference,1/3)
print(rates,difference)
