# JSW Pipes & Tubes — PB MTD Update (2026-12-11)

Live Supabase numbers (project `hztblmccvvarmgxmunrp`), rendered by the `pb-mtd-report` skill.
Splits (region, plant, servable, pipeline) come from one run of `scripts/daily-splits.mjs`, exit 0.

```
PB MTD update as on --->	2026-12-11
Revised Best Estimate --->	⚠️ N/A
Total Orders --->	482.3T
Current Month Orders --->	385.0T
Invoiced MTD --->	468.6T
Invoiced MTD (Previous Month) --->	323.3T
Dispatch D-1 (Current Month) --->	24.7T
Dispatch D Day --->	0T
Confirmed --->	5.9T
Non-confirmed --->	7.8T
Daily Run Rate Required --->	⚠️ N/A
Current inventory --->	2551T
RM HR coil (unslit) --->	240.0T
RM Slit Coil Left --->	734.7T
RM Total --->	974.7T
	
Invoiced MTD - South --->	185.6T
Invoiced MTD - West --->	283.0T
Invoiced MTD - All Regions --->	468.6T
	
Pending to Dispatch - South --->	2.8T
Pending to Dispatch - West --->	11.0T
Pending to Dispatch - All Regions --->	13.7T
	
Invoiced MTD by Plant - Hyderabad --->	51.2T
Invoiced MTD by Plant - NPMD --->	129.9T
Invoiced MTD by Plant - Lepakshi --->	55.9T
Invoiced MTD by Plant - Tapi --->	231.6T
Invoiced MTD by Plant - All Plants --->	468.6T
	
Pending to Dispatch by Plant - Hyderabad --->	5.0T
Pending to Dispatch by Plant - NPMD --->	1.7T
Pending to Dispatch by Plant - Lepakshi --->	2.8T
Pending to Dispatch by Plant - Tapi --->	4.2T
Pending to Dispatch by Plant - All Plants --->	13.7T
	
Produced MTD --->	872.2T
Produced MTD (Previous Month) --->	433.7T
Production D-1 --->	44.3T
Production D Day --->	0T
	
Orders Logged D Day --->	0T
Orders Logged D-1 --->	0T
Orders Logged D-2 --->	51.0T
```

Notes:
- **Best Estimate / Run Rate** — no December target. `distributor_estimates` has **no rows for 2026-12**, so the
  derived plant Best Estimate is nothing (ADR-0001). Enter December estimates on the Sales tab, or give a
  figure, and both lines compute (21 calendar days remain, Dec 11–31 inclusive).
- **Freshness** — latest loaded: orders **2026-12-09**, dispatches **2026-12-10**, production **2026-12-10**.
  So Dispatch D, Production D, Orders D and Orders D-1 read 0 as "no data loaded yet", not zero activity.
- **Confirmed 5.9 T is the live-netted figure** (`liveConfirmed`, ADR-0014): stored `orders.confirmed` sums to
  26.7 T, but 20.8 T of it has since been invoiced per the Zoho register and is netted off, as the Dashboard
  does. ERP formula (release − invoiced) gives 26.1 T, also pre-netting.
- **Invoiced MTD** 468.6 vs 323.3 same days last month: **+145.3 T, +45%**.
- **Produced MTD** 872.2 vs 433.7 same days last month: **+438.5 T, +101%**. Every plant invoiced this month, so
  no `· Hyderabad only` suffix.
- **Current inventory** = produced live-recompute 15,493.1 − invoiced 12,942.5 = **2,550.6 T**. Stored
  production sum is 15,495.2 (Δ 2.1 T vs live — negligible master-weight drift).
- **RM Slit Coil Left 734.7 T** is the Dashboard's *Slit coil stock* (coils not yet assigned to a production,
  full slit weight, ADR-0015), from `buildPlantPipelineSummary`. The skill's legacy `Σ max(0, weight −
  consumed)` SQL gives 1,623.7 T — a different, larger number, not used.

## Verification

| # | Check | Method A | Method B | Verdict |
|---|---|---|---|---|
| 1 | Invoiced MTD (current) | `theoretical_weight` sum = 468.6 | bundle-line sum = 468.580 | ✅ PASS |
| 1 | Invoiced MTD (prev, day-capped) | `theoretical_weight` sum = 323.3 | bundle-line sum = 323.265 | ✅ PASS |
| 2 | Partition — daily dispatch Σ = MTD | script `invoicedAfterD` = 0, Σ plants 468.58 | invoiced_mtd 468.6 | ✅ PASS |
| 3 | Total Orders arithmetic | 468.58 + 5.908 + 7.8 = 482.288 | script `totalOrders` 482.288 | ✅ PASS |
| 4 | Freshness | max order 12-09, dispatch 12-10, production 12-10 | D/D-1 zeros labelled "not loaded" | ✅ PASS |
| 5 | Region partition — invoiced | Σ regions 185.61 + 282.97 = 468.58 | SQL 468.6 | ✅ PASS |
| 6 | Region partition — pending | Σ regions 2.75 + 10.958 = 13.708 | confirmed+nonConf 13.708 | ✅ PASS |
| 7 | Plant partition — invoiced | Σ plants = 468.58 | SQL 468.6 | ✅ PASS |
| 8 | Plant partition — pending | Σ plants = 13.708 | 13.708 | ✅ PASS |
| 9 | Produced MTD | SQL live recompute 872.2 | script Σ plants 872.17 | ✅ PASS |
| 10 | Current inventory | SQL 15,493.1 − 12,942.5 = 2,550.6 | script `fgLeft` 2,550.6 | ✅ PASS |
| 11 | RM HR coil | SQL 240.0 | script 239.995 | ✅ PASS |
| 12 | RM mass balance | inward 17,162.0 − unslit 240.0 = 16,922.0 | slit coil total 16,921.9 (Δ 0.1) | ✅ PASS |

Advisory flags:
- **Confirmed variance** — stored 26.7 / ERP-derived 26.1 vs live-netted 5.9 (used). Expected: netting of
  invoices filed after the last order upload.
- **Slit-coil over-consumption** — unfloored `16,921.9 − 15,484.0 = 1,437.9` vs floored 1,623.7: **185.8 T**
  of allocations exceed their slit coil's weight. Data-hygiene signal on `coil_allocations`, not a stock figure.
- Unmapped share 0; Unattributed 0; multi-state distributors 0; post-D dispatch 0; all plants have invoiced.

## Change vs last report (2026-08-05)

Previous snapshot is four months old (different month, Aug 5 vs Dec 11), so deltas are not like-for-like.

| Line | 2026-08-05 | 2026-12-11 | Δ |
|---|---|---|---|
| Total Orders | 262.0 | 482.3 | +220.3 |
| Current Month Orders | 93.0 | 385.0 | +292.0 |
| Invoiced MTD | 129.2 | 468.6 | +339.4 |
| Invoiced MTD (Prev Month) | 104.5 | 323.3 | +218.8 |
| Confirmed | 56.5 | 5.9 | −50.6 |
| Non-confirmed | 76.3 | 7.8 | −68.5 |
| Current inventory | 1463.8 | 2550.6 | +1086.8 |
| RM HR coil (unslit) | 616.3 | 240.0 | −376.3 |
| RM Slit Coil Left | 695.7 | 734.7 | +39.0 |
| RM Total | 1312.0 | 974.7 | −337.3 |
| Produced MTD | 26.3 | 872.2 | +845.9 |
