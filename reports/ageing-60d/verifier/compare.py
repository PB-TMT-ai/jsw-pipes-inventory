import json, sys, openpyxl
f, exp = sys.argv[1], json.load(open(sys.argv[2]))
ws = openpyxl.load_workbook(f)["Aged over 60d, over 5 MT"]
rows, last = [], [None]*15
for r in ws.iter_rows(min_row=4, max_row=ws.max_row, values_only=True):
    if r[0] == "Total" or not any(c is not None for c in r[3:]): continue
    r = [c if c is not None or i > 2 else last[i] for i, c in enumerate(r)]  # fill merged plant/section/size down
    last = r; rows.append(r)
print("title:", ws["A1"].value)
name = {"hyderabad": "Hyderabad", "npmd": "NPMD", "lepakshi": "Lepakshi", "tapi": "Tapi"}
def key(r):
    t = f"{float(r[3]):.2f}"
    return f"{r[1]}|{r[2]}|{t}"
out = {(r[0], key(r)): r for r in rows}
bad, n = [], 0
assert len(rows) == len(exp) == len(out), (len(rows), len(exp))
for e in exp:
    r = out.get((name[e[0]], e[1]))
    if r is None: bad.append((e[0], e[1], "missing")); continue
    checks = [("onhand", r[5], e[2], .02), ("aged", r[6], e[3], .02), ("0-30", r[8], e[4], .02), ("31-60", r[9], e[5], .02),
              ("61-90", r[10], e[6], .02), ("90+", r[11], e[7], .02), ("oldest_age", r[13], e[9], 0), ("wavg", r[14], e[10], .01),
              ("pct", r[7], e[3] / e[2], 1e-4)]
    for nm, got, want, tol in checks:
        n += 1
        if abs(got - want) > tol + 1e-6: bad.append((e[0], e[1], nm, got, want))
    for nm, got, want in [("oldest", r[12], e[8]), ("codes", r[4], e[11])]:
        n += 1
        if got != want: bad.append((e[0], e[1], nm, got, want))
    n += 1
    if abs(r[8] + r[9] + r[10] + r[11] - r[5]) > .02: bad.append((e[0], e[1], "buckets!=onhand"))
    n += 1
    if abs(r[10] + r[11] - r[6]) > .02: bad.append((e[0], e[1], "61+!=aged"))
# order: aged desc within plant block is the builder's choice; check aged > 5 on every row
assert all(r[6] > 5 for r in rows)
print("cells checked:", n, "discrepancies:", len(bad)); [print(b) for b in bad]
tot = [c for c in ws[24]]
print("total row:", [c.value for c in tot])
