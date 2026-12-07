# Nippon Pipes — Hyderabad HR coils: PO, payment, invoice, inward (Nov 2026)

Supplier: JSW Vijayanagar Works (via JSW ONE Distribution) → Nippon Pipes, Kothur (Hyderabad plant).
PO **SPI-2611031628-748**, dated **3 Nov 2026**. Prepared 7 Dec 2026.

**Sources**
- Invoices: `Nippon_November_JSW_invoice.xlsx` (34 rows). Invoice no = **ODN No** column.
- Inward: live `coils` table, plant `hyderabad` (`date_of_inward`).
- Payments (from the user): ~₹4 L earlier balance, ₹1.50 Cr on 5 Nov, ₹1.80 Cr on 12 Nov, ₹1.60 Cr on 20 Nov.

**How it was built — read before relying on it**
- Invoice → coil match is by thickness + exact net weight (the invoice file carries no coil number). 34/34 matched; 32 unique.
  Rows 21–22 (both 1.6 mm / 19.500 MT) are interchangeable — same date, same value.
- "Paid" is **derived**: payments applied oldest invoice first (FIFO). 19 invoices share 11 Nov, so which
  11-Nov coil a given payment cleared is approximate; totals are firm. A payment advice naming ODNs overrides this.
- If the ₹1.54 Cr balance was only the ₹1.5 Cr payment (no earlier ₹4 L), the amount due is ₹15.1 L, not ₹11.1 L.
- Not checked by the `data-verifier` agent.

## Summary

| Paid on | Amount | Coils (row #) | Invoiced | Received |
|---|---|---|---|---|
| Earlier balance | ₹0.04 Cr | part of 1 | 10 Nov | 16 Nov |
| 5 Nov | ₹1.50 Cr | 1–11 | 10–11 Nov | 16 Nov |
| 12 Nov | ₹1.80 Cr | 11–23 | 11 Nov | 16 Nov |
| 20 Nov | ₹1.60 Cr | 23–34 | 11–23 Nov | 16 Nov – 5 Dec |
| **Still due** | **₹0.11 Cr** | 34 | 23 Nov | 28 Nov |
| **Total** | **₹5.05 Cr** | 34 coils, 647.57 MT | | |

| Coils (row #) | Order → invoice | Invoice → received | Order → received |
|---|---|---|---|
| 1–24 | 7–8 d | 5–6 d | 13 d |
| 25, 27, 33, 34 | 18–20 d | 5 d | 23–25 d |
| 26, 28–32 (HYD-1226-418 to 423) | 18–20 d | 12–14 d | 31–32 d |

## Coil by coil

| # | Coil | Thk (mm) | MT | Invoice no (ODN) | ₹ L | PO date | Paid | Invoiced | Received | Order → invoice | Invoice → received | Order → received |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HYD-1126-411 | 4 | 19.110 | 26VJ2900397733 | 14.5 | 3 Nov | Earlier bal. + 5 Nov | 10 Nov | 16 Nov | 7 d | 6 d | 13 d |
| 2 | HYD-1126-409 | 3 | 19.090 | 26VJ2900397716 | 14.5 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | 7 d | 6 d | 13 d |
| 3 | HYD-1126-408 | 4 | 17.510 | 26VJ2900397709 | 13.3 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | 7 d | 6 d | 13 d |
| 4 | HYD-1126-405 | 2.5 | 17.165 | 26VJ2900397720 | 13.0 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | 7 d | 6 d | 13 d |
| 5 | HYD-1126-410 | 3 | 19.485 | 26VJ2900397745 | 14.8 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | 7 d | 6 d | 13 d |
| 6 | HYD-1126-404 | 1.6 | 18.280 | 26VJ2900399601 | 14.7 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 7 | HYD-1126-401 | 1.6 | 19.310 | 26VJ2900399582 | 15.5 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 8 | HYD-1126-400 | 1.6 | 19.320 | 26VJ2900399587 | 15.5 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 9 | HYD-1126-403 | 1.6 | 19.590 | 26VJ2900399594 | 15.8 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 10 | HYD-1126-402 | 1.6 | 19.190 | 26VJ2900399595 | 15.4 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 11 | HYD-1126-396 | 1.6 | 19.450 | 26VJ2900399605 | 15.7 | 3 Nov | 5 Nov + 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 12 | HYD-1126-397 | 1.6 | 19.075 | 26VJ2900399598 | 15.4 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 13 | HYD-1126-395 | 1.6 | 19.410 | 26VJ2900399579 | 15.6 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 14 | HYD-1126-394 | 1.6 | 19.060 | 26VJ2900399585 | 15.3 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 15 | HYD-1126-392 | 1.6 | 19.210 | 26VJ2900399581 | 15.5 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 16 | HYD-1126-391 | 3 | 19.445 | 26VJ2900399583 | 14.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 17 | HYD-1126-393 | 3 | 19.460 | 26VJ2900399603 | 14.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 18 | HYD-1126-390 | 1.6 | 19.230 | 26VJ2900399588 | 15.5 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 19 | HYD-1126-407 | 1.6 | 19.355 | 26VJ2900399577 | 15.6 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 20 | HYD-1126-398 | 1.6 | 19.135 | 26VJ2900399586 | 15.4 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 21 | HYD-1126-399 | 1.6 | 19.500 | 26VJ2900399580 | 15.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 22 | HYD-1126-413 | 1.6 | 19.500 | 26VJ2900399589 | 15.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 23 | HYD-1126-412 | 3 | 19.165 | 26VJ2900399591 | 14.5 | 3 Nov | 12 Nov + 20 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 24 | HYD-1126-406 | 1.6 | 19.280 | 26VJ2900399578 | 15.5 | 3 Nov | 20 Nov | 11 Nov | 16 Nov | 8 d | 5 d | 13 d |
| 25 | HYD-1126-414 | 4 | 17.520 | 26VJ2900420894 | 13.3 | 3 Nov | 20 Nov | 21 Nov | 26 Nov | **18 d** | 5 d | **23 d** |
| 26 | HYD-1226-421 | 2.5 | 18.160 | 26VJ2900421064 | 13.8 | 3 Nov | 20 Nov | 21 Nov | 5 Dec | **18 d** | **14 d** | **32 d** |
| 27 | HYD-1126-415 | 4 | 19.190 | 26VJ2900420918 | 14.5 | 3 Nov | 20 Nov | 21 Nov | 26 Nov | **18 d** | 5 d | **23 d** |
| 28 | HYD-1226-422 | 2 | 19.370 | 26VJ2900422844 | 14.7 | 3 Nov | 20 Nov | 22 Nov | 5 Dec | **19 d** | **13 d** | **32 d** |
| 29 | HYD-1226-419 | 3 | 18.900 | 26VJ2900422855 | 14.3 | 3 Nov | 20 Nov | 22 Nov | 4 Dec | **19 d** | **12 d** | **31 d** |
| 30 | HYD-1226-420 | 3 | 19.140 | 26VJ2900422177 | 14.5 | 3 Nov | 20 Nov | 22 Nov | 5 Dec | **19 d** | **13 d** | **32 d** |
| 31 | HYD-1226-418 | 3 | 19.280 | 26VJ2900422846 | 14.6 | 3 Nov | 20 Nov | 22 Nov | 4 Dec | **19 d** | **12 d** | **31 d** |
| 32 | HYD-1226-423 | 2 | 19.310 | 26VJ2900424713 | 14.6 | 3 Nov | 20 Nov | 23 Nov | 5 Dec | **20 d** | **12 d** | **32 d** |
| 33 | HYD-1126-417 | 3 | 19.155 | 26VJ2900424737 | 14.5 | 3 Nov | 20 Nov | 23 Nov | 28 Nov | **20 d** | 5 d | **25 d** |
| 34 | HYD-1126-416 | 2 | 19.220 | 26VJ2900424759 | 14.6 | 3 Nov | 20 Nov, **₹11.1 L due** | 23 Nov | 28 Nov | **20 d** | 5 d | **25 d** |
