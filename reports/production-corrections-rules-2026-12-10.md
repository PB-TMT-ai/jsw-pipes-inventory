# Production corrections workbook – rules of record (10-Dec-2026)

File: `reports/Production-corrections-4-plants-2026-12-10.xlsx`. A slim version of
`Production-register-vs-system-4-plants-2026-12-10.xlsx`: same inputs, same keys, same snapshot
(2026-12-10 12:38 UTC), but only the rows an operator has to act on. The full file's rules
(`production-register-vs-system-rules-2026-12-10.md`, rules 0–4) define the register parse, the
system side (non-deleted `productions` joined to `skus` on height×breadth or `nominal_bore`+NB and
thickness), and the key plant × date × size × thickness. Register = actual.

## 5. Which days are listed (per plant sheet)

Let `a` = register (pcs, MT), `s` = system (pcs, MT) for one key. Nippon, Tapi and Lepakshi are
judged on pieces; NPMD (no register pieces) on MT.

- **Entries to delete**: `a` is empty, `s` is not. All of them.
- **Entries to add**: `s` is empty, `a` is not, and `a.MT ≥ 1`. Smaller ones are counted in the
  sheet's note line only.
- **Entries to correct**: both present and the difference is material:
  - pieces plants: `em = (s.pcs − a.pcs) × a.MT / a.pcs` (the difference priced at the register's
    own unit weight). Listed when `|s.pcs − a.pcs| > 10 % of a.pcs` **and** `|em| ≥ 1 MT`, or when
    `|em| ≥ 3 MT`. Exact piece matches are never listed. Everything else is summed into the note line.
  - NPMD: not listed when `|s.MT − a.MT| ≤ max(0.05, 2 %)`. Listed when `> 10 %` and `≥ 1 MT`, or
    `≥ 3 MT`. Everything else goes to the note line.
- **Wrong dates / split batches** (net zero, taken *out* of the delete/add/correct lists):
  - RE-DATE: a delete and an add of the same size × thickness within 4 days and within 5 % in
    quantity → one row "Change date to <register date>".
  - MOVE: two correct rows of the same size × thickness within 4 days, one over by `x`, the other
    short by `x` (± 5 %) → one row "Move x pcs (or MT) from <over day> to <short day>".
  Greedy, first match in date order.

## 6. Columns and remarks

- Delete: Date, SKU (`HxBxT`, `NNNBxT` for CHS), Pcs (blank for NPMD), MT (2 dp), Remarks, Done?.
  Remark "Not in register. Entered <created_at date>"; or "Duplicate of <date> row (…)" when a
  register-backed system entry of the same SKU within 7 days has the same quantity (± 5 %); or
  "Probably the register's <other thickness> of <date> keyed under the wrong thickness" when an
  add row of the same size, other thickness, within 7 days is within 10 % in MT (nearest date wins).
- Add / correct: Date, SKU, Register (actual) "pcs, MT" (MT only for NPMD), System (same form,
  with the individual entries in brackets when more than one), Remarks, Done?.
  Add remark "Enter", or "<T> mm not in SKU master – add the SKU first, then enter" when no `skus`
  row has that size and thickness. Correct remark: "Duplicate: delete the <x>-pc entry (entered …),
  keep the <a>-pc one" when one system entry already equals the register; "Thickness swapped with
  <other SKU> the same day" when another listed row of the same date and size has system quantity
  equal (± 5 %) to this row's register; otherwise "Correct to <a> (system over/short by …)".
- Done? is left blank for the operator. Everything listed was pending at the snapshot.
- Summary sheet: per plant, count and MT of delete rows, add rows (register MT), correct rows
  (system − register MT), and wrong-date rows.

## Worked examples

- Tapi 13-Sep 80x80x4: register 99 pcs; system 99 + 102 (second entered 05-Nov) → correct row,
  remark "Duplicate: delete the 102-pc entry (entered 05-Nov), keep the 99-pc one".
- Tapi 06-Oct 80x40x2: register 560 pcs; system has the batch on 02-Oct → wrong-dates row
  "Change date to 06-Oct".
- NPMD 25-Sep 50x25x1.5: register 16.36 MT, 1.5 mm absent from `skus` → add row, remark "1.5 mm
  not in SKU master…"; and the system's 23-Sep 50x25x1.6 17.35 MT → delete row, remark "Probably
  the register's 50x25x1.5 of 25-Sep…".
- Hyderabad 11/12-Jun 20NBx2.5: 11-Jun short by 720, 12-Jun over by 720 → wrong-dates row
  "Move 720 pcs from 12-Jun to 11-Jun".
- Tapi 11-Sep 80x80x4: 775 vs 768 pcs (0.9 %) → not listed, counted in the note line.
