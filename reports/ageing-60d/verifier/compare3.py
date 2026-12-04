import json, sys, openpyxl
f, exp = sys.argv[1], json.load(open(sys.argv[2]))
wb = openpyxl.load_workbook(f); ws = wb.worksheets[0]
print("sheets:", wb.sheetnames, "dims:", ws.dimensions)
for r in ws.iter_rows(min_row=1, max_row=3, values_only=True): print(r)
print("merges:", sorted(str(m) for m in ws.merged_cells.ranges))
name = {"hyderabad": "Hyderabad", "npmd": "NPMD", "lepakshi": "Lepakshi", "tapi": "Tapi"}
rows, last, bad, n = [], [None] * 7, [], 0
for i, r in enumerate(ws.iter_rows(min_row=4, max_col=7, values_only=True), 4):
    if r[0] == "Total":
        print("total row", i, r); n += 1
        if r[6] not in (None, ""): bad.append((i, "total G not blank", r[6]))
        continue
    if not any(c is not None for c in r): continue
    n += 1
    if r[6] not in (None, ""): bad.append((i, "remark not blank", r[6]))
    r = [c if (c is not None or j > 2) else last[j] for j, c in enumerate(r)]
    last = r; rows.append((i, r))
idx = {(r[0], f"{r[1]}|{r[2]}|{float(r[3]):.2f}"): (i, r) for i, r in rows}
assert len(rows) == len(exp) == len(idx), (len(rows), len(exp), len(idx))
for e in exp:
    hit = idx.get((name[e[0]], e[1]))
    if not hit: bad.append((e[0], e[1], "missing")); continue
    i, r = hit
    for nm, got, want in [("onhand", r[4], e[2]), ("aged", r[5], e[3])]:
        n += 1
        if abs(got - want) > .02: bad.append((i, nm, got, want))
print("order:", [(i, r[0], r[1], r[2], r[3]) for i, r in rows])
print("rows:", len(rows), "checks:", n, "discrepancies:", len(bad)); [print(b) for b in bad]
for ws2 in wb.worksheets[1:]:
    print("--", ws2.title)
    for r in ws2.iter_rows(values_only=True):
        if any(r): print(r)
