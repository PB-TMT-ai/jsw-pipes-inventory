# FG reconciliation, floor count vs system, 10-Dec-2026 — rules of record

Output: `reports/FG-reconciliation-4-plants-2026-12-10.xlsx`. Inputs: four plant floor-count sheets
(photos, transcribed to `floor_<plant>.tsv` next to the build) and the Tapi production register
(`actual.tsv`, 212 rows, 26-Aug → 9-Dec-2026, 75,405 pcs / 3,850.364 MT).

## System FG (every plant tab, columns E–G)
1. Produced = Σ `productions.total_weight`, `deleted` false, for the plant, per physical SKU.
2. Invoiced = Σ `bundle_entries[].weight` over `dispatches`, `deleted` false, where the ENTRY's
   `plant` is the plant (dispatches carry no plant column; the entry does).
3. Physical SKU = product type + size + thickness. All `skus.sku_code`s that resolve to the same
   size × thickness are netted together (the app's canonical key). CHS keys on nominal bore.
4. System FG = produced − invoiced, signed; negative rows are shown, not floored.
5. All time, no date cut-off: the snapshot time is printed on the Summary tab.

## Floor (column D)
6. Floor MT is the sheet's balance / qty column (not FREE, not reserve). A size × thickness on the
   sheet but absent from the system shows system 0; one in the system but not on the sheet shows
   floor 0 with the note "not on floor sheet".
7. Nippon "25.4OD" rows map to system 20NB. NPMD CRFH rows add into the same size × thickness.
8. Floor totals must tie: Tapi 706.63 (sheet prints 706.65, 2-dp rounding), Lepakshi 516.38,
   NPMD 586.20, Nippon 718.102 (= the sheet's FREE 685.103 + reserve 33.0).

## Diff and action (columns H–I)
9. Diff = floor − system FG. |diff| ≥ 3 red, ≥ 1 amber.
10. Action: diff ≤ −3 → REMOVE / check invoices; diff ≥ +3 → ADD; |diff| < 1 → OK; else minor.

## Tapi – production entries tab
11. One row per date × size × thickness where register pieces ≠ system pieces (non-deleted rows).
    DELETE = register has none that day; ADD = system has none; RE-DATE = a DELETE and an ADD of
    the same SKU within 4 days with pieces within 5 %; "reduce pcs" = system above register by ≤10 %;
    otherwise CORRECT.
12. Register totals 75,405 pcs / 3,850.364 MT; the system total on that tab is the live sum of
    non-deleted Tapi productions at snapshot time.

## Worked examples
- Tapi 122x61x6: register 142 pcs / 13.94 MT on 9-Oct, system has no production and 1.93 MT
  invoiced → system FG −1.93, floor 12.01, diff +13.94, ADD (SKU missing from master).
- Nippon 32NB×2: floor 2.770, produced 97.668, invoiced 69.726 → FG 27.942, diff −25.17, REMOVE.
- Nippon 100x50×2: two codes (`RHS-100x50x2.00` produced 252.784 + ERP code 3.851; ERP code
  invoiced 243.596) net to produced 256.635, invoiced 243.596.
