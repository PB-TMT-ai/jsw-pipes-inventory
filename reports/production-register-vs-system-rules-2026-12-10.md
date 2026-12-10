# Production register vs system entries, all plants, 10-Dec-2026 — rules of record

Output: `reports/Production-register-vs-system-4-plants-2026-12-10.xlsx`.
Input: the user's workbook `All_Plants_Production_from_Beginning_Till_Date.xlsx` (copy at
`/tmp/claude-0/s/852700667231/scratchpad/upload/register.xlsx`), four sheets: NPMPD (date, size,
thickness, MT — no pieces), Nippon (date, "SIZE" = size×thickness in one string, pieces, approx
weight), Tapi (date, size, thickness, prime pcs, MT), Lepakshi (date as dd.mm.yyyy text, size,
thickness, total pcs, weight). Sheet totals: Tapi 212 rows / 75,405 pcs / 3,850.364 MT; Lepakshi
110 / 51,465 / 1,895.706; NPMPD 84 / 1,807.952 MT; Nippon 1,230 / 531,204 / 7,872.198 (one stray
"`" row and blank rows are skipped). Plant map: NPMPD → `npmd`, Nippon → `hyderabad`.

## Keys
1. Row key = production date × size × thickness. Size is the sheet's label with spaces and
   "(CRFH)" removed, upper-cased (`50 X 50(CRFH)` → `50X50`); CHS keys on nominal bore (`40NB`).
   System size = `skus.height×breadth`, or `nominal_bore`+`NB` for CHS; thickness = `skus.thickness`.
2. Several register lines on one key are summed; so are several system rows.
3. System rows = `productions` with `deleted` false, keyed on `productions.plant` and
   `date_of_production`. Pieces = `tube_count`, MT = `total_weight`.

## Columns
4. Register pcs/MT, System pcs/MT, System − Register for both. Nippon weights are APPROX, so no
   weight-based action anywhere; NPMD has no pieces, so its pcs columns are blank.
5. Status "Done" when system pcs = register pcs (Tapi, Lepakshi, Nippon), or for NPMD when
   |System MT − Register MT| ≤ max(0.05, 2 % of register MT). Otherwise "Pending".
6. Action on a Pending row: DELETE if the register has nothing on that key; ADD if the system has
   nothing; REDUCE if system pcs exceed register by ≤ 10 %; otherwise CORRECT (pcs, or MT for NPMD).
   Then RE-DATE replaces a DELETE/ADD pair of the same size × thickness within 4 days whose
   quantities are within 5 % (pcs, or MT for NPMD).
7. "System entries" lists each non-deleted system row on that key: pcs / MT (entered <created_at date>).
8. TOTAL row = column sums. Summary = per plant: register keys, register MT, system MT (all
   non-deleted rows for the plant, including keys absent from the register), difference, Done,
   Pending, and counts of DELETE / ADD / RE-DATE / CORRECT+REDUCE actions.

## Worked examples
- Tapi 2026-10-09 122X61×6: register 142 pcs / 13.94 MT, system none → ADD, Pending.
- Lepakshi 2026-09-01 100X100×2: register 440 + 438 = 878 pcs, system 878 pcs → Done (weights
  differ, 28.325 vs 32.421, and that is not an action).
- NPMD 2026-08-29 50X50×1.6: register 41.88 MT, system 41.814 MT → within 2 % → Done.
- NPMD 2026-09-02 50X50×3: register 55.51, system 53.634 → 3.4 % out → CORRECT MT, Pending.
