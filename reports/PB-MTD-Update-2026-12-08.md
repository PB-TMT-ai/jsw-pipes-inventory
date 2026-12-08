# JSW Pipes & Tubes — PB MTD Update (2026-12-08)

Live from Supabase `hztblmccvvarmgxmunrp`; splits from `scripts/daily-splits.mjs` (exit 0).
Best Estimate 4000 T supplied by the user for Dec-2026. No production target supplied.

```
PB MTD update as on --->	2026-12-08
Revised Best Estimate --->	4000T
Total Orders --->	1276.4T
Current Month Orders --->	359.0T
Invoiced MTD --->	393.0T
Invoiced MTD (Previous Month) --->	296.7T
Dispatch D-1 (Current Month) --->	24.3T
Dispatch D Day --->	25.3T
Confirmed --->	63.6T
Non-confirmed --->	819.8T
Daily Run Rate Required --->	150.3T
Current inventory --->	2357T
RM HR coil (unslit) --->	542.5T
RM Slit Coil Left --->	880.8T
RM Total --->	1423.3T
	
Invoiced MTD - South --->	159.7T
Invoiced MTD - West --->	233.3T
Invoiced MTD - All Regions --->	393.0T
	
Pending to Dispatch - South --->	306.9T
Pending to Dispatch - West --->	576.6T
Pending to Dispatch - All Regions --->	883.4T
	
Invoiced MTD by Plant - Hyderabad --->	51.2T
Invoiced MTD by Plant - NPMD --->	105.2T
Invoiced MTD by Plant - Lepakshi --->	29.9T
Invoiced MTD by Plant - Tapi --->	206.6T
Invoiced MTD by Plant - All Plants --->	393.0T
	
Pending to Dispatch by Plant - Hyderabad --->	101.5T
Pending to Dispatch by Plant - NPMD --->	317.6T
Pending to Dispatch by Plant - Lepakshi --->	319.0T
Pending to Dispatch by Plant - Tapi --->	145.2T
Pending to Dispatch by Plant - All Plants --->	883.4T
	
Produced MTD --->	505.0T
Produced MTD (Previous Month) --->	300.1T
Production D-1 --->	49.3T
Production D Day --->	0T
	
Orders Logged D Day --->	30.0T
Orders Logged D-1 --->	49.0T
Orders Logged D-2 --->	25.0T
```

Notes:
- **Run rate** = (4000 − 392.96) ÷ 24 calendar days left (8–31 Dec inclusive) = 150.3 T/day.
- **Confirmed is the netted figure (ADR-0014), 63.6 T.** The ERP's raw `confirmed` column is 171.0 T;
  20 open lines have already been invoiced in Zoho but the ERP snapshot has not caught up.
  `salesKpis` / `liveConfirmed` net that out. The skill's §2 SQL still sums the raw column — stale.
- **RM Slit Coil Left = 880.8 T** = slit coils not yet assigned to a production, at full weight
  (ADR-0015, the Dashboard card). The skill's §2c floored formula gives 1662.3 T — a different,
  larger number, not used.
- **Production D Day 0 T** — latest production row is 2026-12-07: no data loaded yet, not a stopped mill.
- Every plant has invoiced this month, so no `· Hyderabad only` suffix.
- No December distributor estimates exist, so the 4000 T has no per-region split.

## Verification — PASS

| # | Check | Method A | Method B | Verdict |
|---|---|---|---|---|
| 1 | Invoiced MTD dual-method | theoretical_weight 392.960 | line-sum 392.960 | PASS |
| 1 | Invoiced prev (Nov 1–8) | 296.675 | 296.675 | PASS |
| 2 | Dispatch daily partition | Σ days 392.960 | MTD 392.960 | PASS |
| 2 | Orders daily partition | Σ days 359.000 | month 359.000 | PASS |
| 3 | Total Orders arithmetic | 392.960+63.591+819.848 | 1276.399 | PASS |
| 3b | Confirmed (netted) | JS salesKpis 63.591 | SQL re-derivation 63.591 | PASS |
| 4 | Freshness | orders / dispatch to 12-08 | production to 12-07 | noted |
| 5 | Region partition — invoiced | Σ regions 392.960 | SQL 392.960 | PASS |
| 6 | Region partition — pending | Σ regions 883.439 | 63.591+819.848 | PASS |
| 7 | Plant partition — invoiced | Σ plants 392.960 | SQL 392.960 | PASS |
| 8 | Plant partition — pending | Σ plants 883.439 | 63.591+819.848 | PASS |
| — | Current inventory | SQL 2356.609 | script fgLeft 2356.609 | PASS |
| — | Slit coil stock | SQL unassigned 880.820 | script babyLeft 880.820 | PASS |
| — | HR coil unslit | SQL 542.490 | script 542.490 | PASS |

Advisory: Unmapped 0%, Unattributed 0, post-D tonnage 0, multi-state distributors 0.
Stored vs live production weight Δ 2.1 T (15225.6 vs 15223.5) — negligible.
Confirmed variance: stored 171.0 vs Release−Invoiced 168.4 (Δ 2.6 T) — both before netting.

## Change vs last report (2026-08-05 — four months old, so this is a trend, not a day-on-day)

| Line | 2026-08-05 | 2026-12-08 |
|---|---|---|
| Total Orders | 262.0 | 1276.4 |
| Invoiced MTD | 129.2 | 393.0 |
| Confirmed | 56.5 | 63.6 |
| Non-confirmed | 76.3 | 819.8 |
| Current inventory | 1463.8 | 2356.6 |
| RM HR coil (unslit) | 616.3 | 542.5 |
| RM Slit coil | 695.7 (old floored basis) | 880.8 |
| Produced MTD | 26.3 | 505.0 |
