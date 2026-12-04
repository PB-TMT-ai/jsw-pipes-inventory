import json, sys, re, datetime, openpyxl
f, exp = sys.argv[1], json.load(open(sys.argv[2]))
wb = openpyxl.load_workbook(f); ws = wb.worksheets[0]
print("sheets:", wb.sheetnames, "dims:", ws.dimensions)
for r in ws.iter_rows(min_row=1, max_row=3, values_only=True): print(r)
name = {"hyderabad": "Hyderabad", "npmd": "NPMD", "lepakshi": "Lepakshi", "tapi": "Tapi"}
rows, last = [], [None] * ws.max_column
for i, r in enumerate(ws.iter_rows(min_row=4, values_only=True), 4):
    if r[0] == "Total": print("total row", i, r); continue
    if not any(c is not None for c in r): continue
    r = [c if (c is not None or j > 2) else last[j] for j, c in enumerate(r)]
    last = r; rows.append((i, r))
idx = {(r[0], f"{r[1]}|{r[2]}|{float(r[3]):.2f}"): (i, r) for i, r in rows}
assert len(rows) == len(exp) == len(idx), (len(rows), len(exp), len(idx))
bad, n = [], 0
for e in exp:
    hit = idx.get((name[e[0]], e[1]))
    if not hit: bad.append((e[0], e[1], "missing")); continue
    i, r = hit
    for nm, got, want in [("onhand", r[4], e[2]), ("aged", r[5], e[3])]:
        n += 1
        if abs(got - want) > .02: bad.append((i, nm, got, want))
    note = r[6]; pct = round(100 * e[3] / e[2])
    want_note = ("All stock aged" if pct == 100 and abs(e[3]-e[2]) < 1e-6 else f"{pct}% aged") + \
        f"; oldest batch {e[9]} days (made {datetime.date.fromisoformat(e[8]).strftime('%d-%b')})"
    n += 1
    if note != want_note: bad.append((i, "note", note, want_note))
print("rows:", len(rows), "cells checked:", n, "discrepancies:", len(bad)); [print(b) for b in bad]
# grouping: plants contiguous, same size contiguous within plant
seq = [r[0] for _, r in rows]; print("plant order:", [p for k, p in enumerate(seq) if k == 0 or seq[k-1] != p])
for ws2 in wb.worksheets[1:]:
    print("--", ws2.title, ws2.max_row, "rows")
