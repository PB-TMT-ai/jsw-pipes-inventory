# Plant Order & Inventory summary — rules of record

**Status: columns and BE treatment chosen by the user on 5 Nov 2026** (BE by region = option A; order
in hand = Confirmed + Non-confirmed; four ageing buckets beside physical inventory; Excel file). Every
other rule reuses a rule already signed off elsewhere and says where. The builder
(`scripts/plant-order-inventory.mjs`) and the independent checker (`.claude/agents/data-verifier.md`)
both work to this file. A rule changes here first, then in code.

Examples are live data **as of 4 Nov 2026** (latest invoice and order dated 4 Nov). They explain a rule;
they are not expected values for another day.

| # | Rule | Real example (4 Nov 2026) |
|---|---|---|
| P1 | **Rows.** Nippon (S), Lepakshi (S), NPMD (W), Tapi (W), then **All plants**. Plant id `hyderabad` shows as **Nippon** (Inventory Snapshot S5). The letter is the plant's service area off the plant master (`serves`): S = South, W = West. | — |
| P2 | **BE (region)** = Σ live (`deleted` not true) `distributor_estimates.best_estimate` for the **month of the as-of date**, each estimate placed on its distributor's region by the app's distributor region rule (most recent ship-to state → state region, distributor-master override wins). A region's BE is printed **once, across the plants that serve it** (South over Nippon + Lepakshi, West over NPMD + Tapi), never split between them. **All plants** BE = Σ of every live estimate for the month. BE for a region no plant serves, or for `Unmapped`, is named in a note under the table, not dropped. | Nov 2026: 1 estimate, 0 MT, South. South BE **0**, West BE **0**, All plants **0**. |
| P3 | **Confirmed** = Σ over **open** order lines (order status not *Delivered*) of Confirmed **netted against invoices already matched to the line** (`liveConfirmed`, ADR-0014), grouped by the order line's own `plant`. The whole open book, not this month only. | Nippon 67.4 MT (raw column 69.7 MT; 2.4 MT of it sits on Delivered lines). |
| P4 | **Non-confirmed** = Σ over the same open lines of `non_confirmed` as stored. Lines with status *Delivered* are **out**, whatever their Non-confirmed column says. | Nippon **71.8 MT**. The raw column reads 622.6 MT; 550.7 MT of it sits on 326 Delivered lines and is not open book. |
| P5 | **Order in hand** = Confirmed + Non-confirmed (P3 + P4): the app's *Pending to Serve*. | Nippon 139.2; All plants **693.8 MT**. |
| P6 | **Physical inventory** = Inventory Snapshot **S2**: produced − invoiced per plant per size key, floored at 0 per size, summed. Production weight = tubes × SKU `weightPerTube`. | All plants **2,535.2 MT**. |
| P7 | **Days of inventory** = Inventory Snapshot **S3**: inventory ÷ (MT invoiced in the 30 days ending on the as-of date, inclusive ÷ 30). Nothing invoiced in the window → `-`. All plants uses the summed inventory and summed sales. | All plants 2,535.2 ÷ (2,843.6 ÷ 30) = **27 days**; NPMD 66. |
| P8 | **Ageing 0–30 / 31–60 / 61–90 / 90+ days** = Inventory Snapshot **S10** method with four buckets: per plant and size key, invoices drain the **oldest** production first; each surviving layer is aged as-of date − production date. 0–30 means 0 to 30 days inclusive, 31–60, 61–90, and 90+ is 91 or more. The four buckets of a plant **sum to its physical inventory** (P6). | Nippon: 391.9 / 106.8 / 12.2 / 158.9 = 669.8 MT. |
| P9 | **Unattributed** (an order line or stock with no plant on the master) is left out of the plant rows and All plants and named in a note under the table. A file with none says so. | None on 4 Nov. |
| P10 | **Freshness.** The file states its as-of date and the latest invoice / order date it read. | Invoices and orders to 4 Nov 2026. |

## SKU wise sheet (user, 5 Nov 2026: "make it SKU wise")

| # | Rule | Real example (4 Nov 2026) |
|---|---|---|
| P11 | **SKU = size key**, Inventory Snapshot **S1**: section + size + thickness off the SKU master. ERP code, IS standard and length do not split a SKU. An order line's SKU is its `mm_id` resolved through the master. A code the master does not carry is its own row, shown by the order line's description with Section and Thickness printed `-`, listed after the plant's mapped SKUs. | 5 open lines, 55.0 MT order in hand, carry codes not on the master (e.g. Lepakshi `1140-13075-10097151`, RHS 25x12x1.60, 25.0 MT). |
| P12 | **Rows** = every plant × SKU with order in hand, physical inventory or opening inventory (P17) above 0.0005 MT. Plant order as P1, then SHS, RHS, CHS, then size and thickness ascending. **Each plant's SKU rows sum exactly to its plant row** on Confirmed, Non-confirmed, Order in hand, Physical inventory and all four ageing buckets. A bottom row carries the sum of all SKU rows (= All plants on every column except Available, WIP and Coil not available, which P18 narrows on the Plant summary). | 242 rows: Nippon 85, Lepakshi 52, NPMD 55, Tapi 50. Two rows print 0.0 / 0.0 (0.05 MT together) and are kept so the sums stay exact. |
| P13 | **Columns** = the plant sheet's, **without BE**: a Best Estimate is typed per distributor in MT and carries no SKU. Confirmed / Non-confirmed / Order in hand as P3–P5, per line, on the line's SKU. Confirmed netting uses the plant's invoices of the month up to the as-of date, the same rows the plant row uses. Physical inventory and ageing as P6 and P8 at SKU level. **Days of inventory** = the SKU's inventory ÷ (the SKU's MT invoiced from that plant in the 30 days ending on the as-of date ÷ 30); no sale in the window → `-`. | Nippon SHS 25x25 × 2: 23.4 MT, **20 days**. Nippon SHS 25x25 × 2.5: 17.7 MT, no sale in 30 days → `-`. Nippon RHS 75x25 × 2 (6 Nov: 0 MT on hand, kept for its 3.09 MT opening, 16.0 MT sold in 30 days) → **0**, never `-`. |

## Available, WIP, Coil not available, Opening (user, 5 Nov 2026)

Placed after Non-confirmed on both sheets, in this order. The user chose each definition on 5 Nov
2026 from the options offered. Examples are live data **as of 5 Nov 2026** (invoices and orders to
5 Nov, production to 4 Nov).

| # | Rule | Real example (5 Nov 2026) |
|---|---|---|
| P14 | **Available inventory** = **min(Physical inventory (P6) − Confirmed (P3), Non-confirmed (P4))** per SKU — never more than the SKU's Non-confirmed order (user, 5 Nov 2026), so a SKU with no Non-confirmed order reads 0, or its negative when it is over-confirmed (min(Physical − Confirmed, 0)). **Can be negative**: a negative is a size promised beyond what is on the floor, and it is shown, not floored. Plant row = Σ of its SKU rows (narrowed by P18). | *(amended example below the table)* |
| P15 | **WIP (Coil + Slit)** = Inventory Snapshot **S14** RM: mother coil not yet slit (actual weight, else invoice weight, − Σ its live baby coils, floored at 0 per coil) + baby coil not assigned to any live production, at full slit weight. Each coil at its own stored plant. **Plant sheet**: the plant's whole WIP. **SKU sheet**: the plant's WIP in every coil gauge that **can roll the SKU's thickness** under the plant's RM→FG thickness sheet (`RM_TO_FG_THICKNESS`: e.g. 2.0 mm pipe ← 2.0 or 2.1 mm coil; 3.2 mm pipe ← 3.0 or 3.2 mm coil). Width is **not** matched (user chose thickness only). The same coil repeats on every SKU of that thickness, so **the SKU column does not add up** and its total row is blank. A SKU not on the master has no known thickness: `?`. | Nippon 331.2 MT = 216.8 mother + 114.4 baby; Tapi 176.0 MT, all baby (no unslit mother). Nippon SHS 25x25 × 2 shows 39.0 MT (all Nippon 2.0 + 2.1 mm coil). |
| P16 | **Coil not available** = order in hand that neither finished stock nor coil can cover. Per SKU, **need** = max(0, Order in hand − Physical inventory). Per plant, pipe thicknesses in **ascending** order each draw coil from the gauges P15 allows, **own gauge first**, then the others ascending; coil one thickness takes is gone for the next. What a thickness still lacks is split across its SKUs **in proportion to their need**. Coil tonnage converts to pipe 1:1 (no yield loss assumed). Plant row = Σ SKU rows. A SKU not on the master: `?`, not counted, and its order in hand named in the notes. | Lepakshi 2.0 mm: 12 SKUs need 81.28 MT, 2.0 + 2.1 mm coil 21.93 MT → **59.35 MT** short; RHS 100x50 × 2 (need 20.0) carries 14.60 of it. NPMD SHS 150x150 × 5: 15.0 MT ordered, no stock, no 5.0 mm coil → 15.0. |
| P17 | **Opening inventory** = finished stock at the close of the day before the 1st of the as-of month: per plant × size, produced dated before the 1st − invoiced dated before the 1st, **floored at 0 per size** (as P6), summed. Production weight = tubes × `weightPerTube`. A size with opening stock but nothing now (no stock, no order) still gets a SKU row, so SKU openings sum to the plant's. | Nippon **642.5 MT** opening on 1 Nov against 631.6 MT physical now. |

P14 amended 5 Nov 2026 — example: Nippon SHS 25x25 × 2 holds 23.4 MT, nothing Confirmed, no Non-confirmed → Available **0** (was 23.4). Nippon SHS 30x30 × 1.6: 0.4 − 1.6 = −1.3, below its 2.0 Non-confirmed → **−1.3** (unchanged).

## Plant summary counts only SKUs with a Non-confirmed order (user, 5 Nov 2026)

| # | Rule | Real example (5 Nov 2026) |
|---|---|---|
| P18 | On the **Plant summary** only, **Available inventory**, **WIP** and **Coil not available** cover just the plant's SKUs (P11) with **Non-confirmed > 0.0005 MT**. Available = Σ of those SKUs' P14. Coil not available = Σ of those SKUs' P16 share, with P16's placement unchanged (every open order, confirmed included, draws coil). WIP = the plant's P15 coil in every gauge that can roll **at least one** of those SKUs' thicknesses, each coil counted once. A SKU not on the master has no thickness, so it adds to Available but not to WIP or Coil not available; its Non-confirmed is named in the notes. The plant's whole WIP is named in the notes. The **SKU wise** sheet is unchanged: every SKU, every column, and its bottom row stays the **sum of its own rows** (so its Available and Coil not available are larger than the Plant summary's All plants). All plants = Σ plant rows. | Nippon: 21 SKUs with Non-confirmed. Available **29.0** under amended P14 (all SKUs: 25.0; before the cap, 145.0), WIP **220.6** of 331.2 (no Non-confirmed SKU at Nippon is rolled from the other 110.6 MT of coil), Coil not available **18.5** of 20.2. Lepakshi: 36 SKUs, 45.0 MT of their Non-confirmed on codes not on the master. |

## Revised 6 Nov 2026 (user): WIP for Non-confirmed only, and FTL

| # | Rule | Real example (data to 5 Nov, read 6 Nov 2026) |
|---|---|---|
| P15r | **WIP (Coil + Slit) for Non-confirmed** replaces P15's coil count. Per SKU, the Non-confirmed that stock cannot serve is **need = Non-confirmed − max(0, Available)**. Coil (S14: unslit mother + unused slit coil, each at its own plant) is placed per plant with P16's order (pipe thicknesses ascending; own gauge first, then the other gauges the RM→FG sheet allows, ascending; a thickness's shortfall shared by need). **WIP** on a SKU = coil placed on it (≤ its need). Confirmed orders do not draw coil here. | All plants 1,022 MT under the old P15 → **189 MT** coil actually used for Non-confirmed. NPMD 1.6 mm: 249 MT of coil, 11.8 MT needed. |
| P16r | **Coil not available** = need − WIP per SKU (the Non-confirmed part only). So for every SKU on the master, **Non-confirmed = max(0, Available) + WIP + Coil not available**; a SKU not on the master shows `?` for both and its Non-confirmed is named in the notes. Plant row (P18) = Σ over SKUs with Non-confirmed; the builder stops if a plant's parts do not add back to its Non-confirmed. | Nippon 45.8 = 13.6 + 15.7 + 16.5. Lepakshi 212.1 = 22.5 + 50.9 + 93.7 + 45.0 not on the master. |
| P19 | **FTL** = full **25 MT** trucks the plant can load **today from finished stock** (P6) against its open order lines (Confirmed **and** Non-confirmed; order line's own plant), **one distributor and one plant per truck**. Stock of a size goes to that size's open lines **Confirmed first, then Non-confirmed, each oldest order date first** (ties by ERP distributor code, else normalised name). A distributor's load L makes floor(L ÷ 25) trucks, **plus one when the remainder is 24 MT or more** (indent plan R8: 24+ MT = Full). Plant FTL = Σ over its distributors; All plants = Σ plants. | Tapi: PROVACK 52.8 MT → **2** trucks (25 + 25, 2.8 MT left). Lepakshi: SST 22.4 MT → **0** (under 24). All plants **2**. |

## One-table mail (user, 6 Nov 2026)
The email carries **one table only**, no SKU lists. Columns, in order: Plant · **Physical inventory** · Order in hand ·
Confirmed · Non-confirmed · Available* · Coil + Slit for non-confirmed* · Coil not available* · FTL (25 MT trucks) ·
Opening · Days of inventory · Ageing 0–30 / 31–60 / 61–90 / 90+. **BE is not shown in the mail** (P2 still applies to the
Excel). Under the table: the data cut-off line (P10) and the notes (definitions, P4, P9, near-full trucks ≥ 15 MT).
Built by `scripts/plant-order-inventory-mail.py --table-only`.

## FTL counts Non-confirmed only (user, 30 Nov 2026: "i want ftl column to reflect only non-confirmed orders")

| # | Rule | Real example (data to 29 Nov, orders to 30 Nov 2026) |
|---|---|---|
| P19n | Amends P19. Stock is still allocated **Confirmed first, then Non-confirmed** (Confirmed keeps its claim on the floor), but **only the Non-confirmed allocation loads FTL trucks**. Truck rule unchanged: floor(L ÷ 25), +1 when the remainder is 24 MT or more. So a plant's Σ loaded Non-confirmed = its **From stock** (M3). | All plants **1** truck (was 5): Lepakshi SST STEEL CORPORATION 24.2 MT. Nearest misses: Lepakshi PROVACK 23.0, Nippon ARIHANT 21.0. Nippon loaded 59.00 = From stock 59.00. |

## FTL truck SKU sheet (user, 30 Nov 2026: "give sheet for skus in ftl")

| # | Rule | Real example (data to 29 Nov, orders to 30 Nov 2026) |
|---|---|---|
| P20 | Workbook `FTL-Truck-SKUs-<date>.xlsx`, one row per **truck × SKU (size key, P11) × order no. × order type**, a **Truck total** row under each truck, an **All plants** row. Only distributors with at least one FTL truck (**P19n**). Each distributor's loaded **Non-confirmed** lines, in allocation order (oldest order date first, ties by distributor code; Confirmed takes its stock first but is not loaded), fill truck 1 to 25 MT, then truck 2, …; a line that crosses 25 MT is split at the boundary. A distributor's last truck may carry 24–25 MT (P19's 24 MT = full). Lines beyond the distributor's full trucks are **left over** and named per distributor in a note, not listed. Truck count and Σ truck MT equal the mail's FTL column and P19's `min(load, trucks × 25)`. Trucks are numbered per plant (`Nippon-1`, `Nippon-2`). | Under P19n: 1 truck, Lepakshi-1 = SST STEEL CORPORATION 24.2 MT, order type Non-confirmed only. |

## Order status mail (user, 30 Nov 2026) — replaces the 6 Nov one-table layout
Built by `scripts/plant-order-inventory.mjs --be <plant>=<MT>,…` then `scripts/plant-order-inventory-mail.py --table-only --to "<names>"`.
Rows: Nippon, Lepakshi, **South**, NPMD, Tapi, **West**, **All plants**. Column groups, in order:

| # | Column | Rule | Real example (data to 29 Nov, orders to 30 Nov 2026) |
|---|---|---|---|
| M1 | Finished stock · Physical inventory | P6 | Nippon 714 |
| M2 | Orders · Order in hand / Confirmed / Non-confirmed | P5 / P3 / P4 | Nippon 219 / 73 / 146 |
| M3 | **From stock** | Σ over the plant's SKUs with Non-confirmed of **max(0, Available)** (P14, P18) — a size over-confirmed serves nothing. | Nippon 59 (Available P14 sums to 57: one SKU at −2) |
| M4 | **From coil at plant** | WIP for Non-confirmed (P15r) | Nippon 61 |
| M5 | **Needs new coil** | Coil not available (P16r) **+ Non-confirmed on codes not in the SKU master** (no thickness, so no coil can be matched). M3 + M4 + M5 = Non-confirmed exactly. | Nippon 24 + 2 = 26; 59 + 61 + 26 = 146 |
| M6 | Dispatch · FTL (25 MT trucks) | P19 as amended by **P19n** (Non-confirmed only) | All plants 1 |
| M7 | **BE Initial** | Typed per plant by the user (`--be`), not read from the database (per-distributor estimates for Nov-2026 hold one 0 MT row). | 1,000 each, user 30 Nov 2026 |
| M8 | **Invoiced MTD** | `buildPlantMtdSummary` `invoicedMtd`: invoice entries of the as-of month up to the as-of date, by the entry's plant. Plants + Unattributed tie to the company total. | Tapi 753; All plants 1,730 |
| M9 | **% of BE** = Invoiced MTD ÷ BE Initial, whole %. **Gap to BE** = max(0, BE Initial − Invoiced MTD). | Nippon 48%, gap 519 |
| M10 | Days of inventory, Ageing | P7, P8. Colour (user's sample, 30 Nov), applied to the **whole-day figure as printed**: green 7–44, amber 45–60, red under 7 or over 60; 90+ red when ≥ 0.5. | NPMD 91 red; Nippon 45 amber |
| M11 | **South / West** rows | Plain sums of their plants (by plant master `serves`); days of inventory re-derived as Σ inventory ÷ (Σ 30-day sales ÷ 30). | South 1,167 MT, 46 days |
| M12 | **FTL dispatch table** (user, 30 Nov 2026: "give table for ftl dispatch") | Under the notes: one row per truck × SKU × order no. (P20's rows, order type dropped since P19n loads Non-confirmed only), MT to 1 decimal, a **Truck total** row per truck and an **All plants** row whose truck count equals the FTL column. Rows are rounded separately, so they can miss the truck total by 0.1. No truck → the line "No full truck can be loaded today." | Lepakshi-1, SST STEEL CORPORATION, 7 rows, 24.2 MT; 1 truck. |

## Display
- MT to 1 decimal, days as whole numbers, `en-IN` grouping. One row per plant, All plants bold.
- Column order: Plant · BE (region) · Order in hand · Confirmed · Non-confirmed · Available inventory ·
  WIP (Coil + Slit) · Coil not available · Opening inventory · Physical inventory · Days of inventory ·
  0–30 · 31–60 · 61–90 · 90+ days. The SKU sheet has Section · Size · Thickness in place of BE.
- A notes block under the table carries each column's definition and the P2/P4/P9 notes.
