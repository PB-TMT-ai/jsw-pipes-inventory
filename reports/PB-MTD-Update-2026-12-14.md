# PB MTD Update — 2026-12-14

Best Estimate 4000 T (user-supplied). Production target not supplied. Live Supabase `hztblmccvvarmgxmunrp`;
splits from `scripts/daily-splits.mjs --date 2026-12-14` (exit 0, every tie-out passed).

```
PB MTD update as on --->	2026-12-14
Revised Best Estimate --->	4000T
Total Orders --->	963.5T
Current Month Orders --->	842.0T
Invoiced MTD --->	648.0T
Invoiced MTD (Previous Month) --->	515.6T
Dispatch D-1 (Current Month) --->	85.1T
Dispatch D Day --->	0T   (no data loaded yet — max dispatch date 2026-12-13)
Confirmed --->	218.7T
Non-confirmed --->	96.8T
Daily Run Rate Required --->	186.2T   (18 calendar days left incl. today)
Current inventory --->	2290T
RM HR coil (unslit) --->	197.7T
RM Slit Coil Left --->	927.2T
RM Total --->	1124.9T
	
Invoiced MTD - South --->	236.2T
Invoiced MTD - West --->	411.8T
Invoiced MTD - All Regions --->	648.0T
	
Pending to Dispatch - South --->	79.1T
Pending to Dispatch - West --->	236.4T
Pending to Dispatch - All Regions --->	315.5T
	
Invoiced MTD by Plant - Hyderabad --->	71.9T
Invoiced MTD by Plant - NPMD --->	154.8T
Invoiced MTD by Plant - Lepakshi --->	55.9T
Invoiced MTD by Plant - Tapi --->	365.4T
Invoiced MTD by Plant - All Plants --->	648.0T
	
Pending to Dispatch by Plant - Hyderabad --->	105.0T
Pending to Dispatch by Plant - NPMD --->	0T
Pending to Dispatch by Plant - Lepakshi --->	52.8T
Pending to Dispatch by Plant - Tapi --->	157.7T
Pending to Dispatch by Plant - All Plants --->	315.5T
	
Produced MTD --->	953.0T
Produced MTD (Previous Month) --->	562.6T
Production D-1 --->	0T   (no data loaded yet — max production date 2026-12-12)
Production D Day --->	0T   (no data loaded yet)
	
Orders Logged D Day --->	25.0T
Orders Logged D-1 --->	40.0T
Orders Logged D-2 --->	218.0T
```

## Verification

| # | Check | Method A | Method B | Verdict |
|---|---|---|---|---|
| 1 | Invoiced dual-method (cur / prev) | theoretical_weight 648.0 / 515.6 | bundle lines 648.000 / 515.640 | PASS |
| 2 | Partition (daily dispatch / daily orders) | 648.000 / 842.000 | 648.0 / 842.0 | PASS |
| 3 | Total Orders arithmetic | 648.0 + 218.724 + 96.75 = 963.474 | script totalOrders 963.474 | PASS |
| 4 | Freshness | max order 2026-12-14, max dispatch 2026-12-13, max production 2026-12-12 | D dispatch / D, D-1 production = no data yet | NOTE |
| 5 | Region partition — invoiced | Σ regions 648.00 (JS) | 648.0 (SQL) | PASS |
| 6 | Region partition — pending | Σ regions 315.474 (JS) | live confirmed 218.724 + 96.75 (JS book) | PASS |
| 7 | Plant partition — invoiced | Σ plants 648.00 | 648.0 | PASS |
| 8 | Plant partition — pending | Σ plants 315.474 | 315.474 | PASS |
| 9 | FG reconciliation | produced live 15411.9 − invoiced 13122.0 = 2289.9 | plantPipeline fgLeft 2289.9 | PASS |

Advisory flags
- **Confirmed: skill SQL vs app.** The skill's §2 SQL (Σ stored `confirmed`) gives 298.0 T; the app's
  `salesKpis` nets each line's invoiced surplus (`liveConfirmed`, ADR-0014) and gives 218.7 T. Report uses
  the app figure, as every surface does. The skill's SQL and its "ERP formula" check (297.8) predate ADR-0014.
- **RM slit coil: skill SQL vs app.** The skill's §2c `Σ max(0, weight − consumed)` gives 1892.2 T; the
  Dashboard's Slit coil stock (ADR-0015, unassigned slit coils at full weight) is 927.2 T. Report uses the
  Dashboard figure. §2c of `pb-mtd-report` is stale.
- Stored vs live produced: 15414.0 vs 15411.9 (Δ 2.1 T; master weight edits post-save). Minor.
- Mass balance: inward 17321.2 − unslit 197.7 = 17123.5 == Σ slit weight 17123.5. Exact.
- No Unmapped region, no Unattributed plant, no post-D dispatch, no multi-state distributors.
- Per-region Best Estimate unavailable: `distributor_estimates` has no rows for 2026-12.

## Change vs last report (2026-08-05, Aug MTD — not like-for-like)

| Line | 2026-08-05 | 2026-12-14 |
|---|---|---|
| Total Orders | 262.0 | 963.5 |
| Invoiced MTD | 129.2 | 648.0 |
| Confirmed | 56.5 | 218.7 |
| Current inventory | 1463.8 | 2290 |
| RM Total | 1312.0 | 1124.9 |
| Produced MTD | 26.3 | 953.0 |
