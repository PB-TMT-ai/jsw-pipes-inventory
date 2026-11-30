# PB MTD Update — 2026-11-30

Best Estimate 3000 T and production target 2500 T supplied by the user for Nov-2026.
Confirmed and RM Slit Coil are the app's figures (`scripts/daily-splits.mjs`): Confirmed is netted
against matched invoices (ADR-0014), slit coil counts only coils not yet given to a production (ADR-0015).

```
PB MTD update as on --->	2026-11-30
Revised Best Estimate --->	3000T
Total Orders --->	3023.4T
Current Month Orders --->	2576.0T
Invoiced MTD --->	1730.1T
Invoiced MTD (Previous Month) --->	2740.7T
Dispatch D-1 (Current Month) --->	89.8T
Dispatch D Day --->	0T   (no data loaded yet — last invoice date 2026-11-29)
Confirmed --->	168.1T
Non-confirmed --->	1125.2T
Daily Run Rate Required --->	1269.9T   (1 calendar day left, counting today)
Current inventory --->	1937T
RM HR coil (unslit) --->	401.1T
RM Slit Coil Left --->	779.3T
RM Total --->	1180.4T
	
Invoiced MTD - South --->	1083.6T
Invoiced MTD - West --->	646.5T
Invoiced MTD - All Regions --->	1730.1T
	
Pending to Dispatch - South --->	668.5T
Pending to Dispatch - West --->	624.9T
Pending to Dispatch - All Regions --->	1293.3T
	
Invoiced MTD by Plant - Hyderabad --->	481.4T
Invoiced MTD by Plant - NPMD --->	211.5T
Invoiced MTD by Plant - Lepakshi --->	284.1T
Invoiced MTD by Plant - Tapi --->	753.1T
Invoiced MTD by Plant - All Plants --->	1730.1T
	
Pending to Dispatch by Plant - Hyderabad --->	218.8T
Pending to Dispatch by Plant - NPMD --->	318.1T
Pending to Dispatch by Plant - Lepakshi --->	586.0T
Pending to Dispatch by Plant - Tapi --->	170.4T
Pending to Dispatch by Plant - All Plants --->	1293.3T
	
Produced MTD --->	1204.1T
Produced MTD (Previous Month) --->	3382.5T
Production D-1 --->	0T   (no data loaded yet — last production date 2026-11-28)
Production D Day --->	0T   (no data loaded yet)
	
Orders Logged D Day --->	30.0T
Orders Logged D-1 --->	144.0T
Orders Logged D-2 --->	207.0T
```

## Verification

| # | Metric | Method A | Method B | Verdict |
|---|---|---|---|---|
| 1 | Invoiced MTD | `theoretical_weight` 1730.1 | line-sum 1730.050 | PASS |
| 1 | Invoiced prev (1–30 Oct) | 2740.7 | line-sum 2740.715 | PASS |
| 2 | Dispatch partition | Σ daily 1730.1 | MTD 1730.1 | PASS |
| 2 | Orders partition | Σ daily 2576.0 | month 2576.0 | PASS |
| 3 | Total Orders | 1730.05 + 168.13 + 1125.21 = 3023.4 | `plantSplit.totals.totalOrders` 3023.39 | PASS |
| 4 | Freshness | orders to 11-30, invoices to 11-29, production to 11-28 | — | Dispatch D, Production D-1/D are "not loaded" |
| 5 | Region invoiced | Σ regions 1730.05 (JS) | SQL 1730.05 | PASS |
| 6 | Region pending | Σ regions 1293.34 (JS, netted) | SQL raw `confirmed` 202.2 + 1125.2 = 1327.4 | PASS vs app; raw SQL is 34.1 T higher — see flag |
| 7 | Plant invoiced | Σ plants 1730.05 | SQL 1730.05 | PASS |
| 8 | Plant pending | Σ plants 1293.34 | = region total | PASS |
| — | Plant pipeline | produced / FG / RM tie to All Plants | script checks | PASS |

### Flags
- **Confirmed: skill SQL is stale.** Raw Σ `orders.confirmed` = 202.2 T; ERP Release − Invoiced = 192.8 T;
  app (`liveConfirmed`, ADR-0014) = 168.1 T. The 34.1 T is confirmed tonnage already invoiced but not yet
  off the order snapshot. Report uses the app figure. `pb-mtd-report` §2 / §5 SQL should net the same way.
- **Slit coil: skill SQL is stale.** §2c's Σ max(0, weight − consumed) = 1512.3 T; ADR-0015 (slit coils not
  yet assigned to a production, full weight) = 779.3 T — the Dashboard figure, used here.
- **No region Best Estimate.** `distributor_estimates` holds one Nov row (SST Steel, 0 T), so Σ distributor
  plan ≠ 3000; no BE split by region is printed.
- FG stored-vs-live delta: 14274.3 − 14272.0 = 2.3 T (minor master-weight edits after save).
- Mass balance: inward 15976.0 − unslit 401.1 = 15574.9 ≈ slit total 15574.8 (0.1 T).
- Unmapped / Unattributed / post-D tonnage: all 0. Every plant has invoiced this month (no suffix).

## Change vs last report (2026-08-05)

Last snapshot is ~4 months old, so this is a month-over-month view, not a daily delta.

| Line | 2026-08-05 | 2026-11-30 | Δ |
|---|---|---|---|
| Total Orders | 262.0 | 3023.4 | +2761.4 |
| Current Month Orders | 93.0 | 2576.0 | +2483.0 |
| Invoiced MTD | 129.2 | 1730.1 | +1600.9 |
| Confirmed | 56.5 | 168.1 | +111.6 |
| Non-confirmed | 76.3 | 1125.2 | +1048.9 |
| Current inventory | 1463.8 | 1937.2 | +473.4 |
| RM HR coil (unslit) | 616.3 | 401.1 | −215.2 |
| RM Slit Coil Left | 695.7 | 779.3 | +83.6 (method changed, ADR-0015) |
| RM Total | 1312.0 | 1180.4 | −131.6 |
| Produced MTD | 26.3 | 1204.1 | +1177.8 |
