# Tapi — HR coils: PO, payment, invoice, inward (Nov 2026)

Supplier: JVML Vijayanagar (via JSW One Distribution), ship-to Limla. PO **SPI-2611041131-605**, dated **4 Nov 2026**.
Prepared 7 Dec 2026.

**Sources**
- Invoices: `Tapi_JSW_Invoice_Nov.xlsx` (45 rows). Invoice no = **ODN No**.
- Inward: live `coils` table, plant `tapi`.
- Payments (from the user): ₹2.00 Cr 16 Nov, ₹3.50 Cr 21 Nov, ₹0.15 Cr 23 Nov, ₹1.50 Cr 4 Dec = ₹7.15 Cr.

**How it was built — read before relying on it**
- Invoice → coil match is by thickness + width + exact net weight (no coil number on the invoice). 14 coils matched.
  † TAP-1126-153 matched at 0.005 MT off (27.46 entered vs 27.455 invoiced) — the only non-exact match.
- "Paid" is **derived**: payments applied oldest invoice first (FIFO), same-day invoices in ODN order. Totals are firm;
  which same-day invoice a payment cleared is not. A payment advice naming ODNs overrides this.
- TAP-1126-143 (23 Nov, 4 × 1250, 19.845 MT) is **not on this invoice file** — another PO/supplier; left out.
- Not checked by the `data-verifier` agent.

**Data fix made 7 Dec 2026** — input coil 26369082 (4 × 1500, 28.97 MT) was entered three times.
The invoice file has it once (ODN 26JM2992114163). TAP-1126-158 and TAP-1126-159 (no slit coils, no production) were
removed (`deleted = true`); TAP-1026-151 is kept because it has 3 slit coils and 2 productions against it.
TAP-1026-151's inward date still reads **28 Oct** — impossible, as it was invoiced 16 Nov; its duplicates said 28 Nov,
which this report uses (*). The date itself is not yet corrected.

## Summary

| | Coils | MT | ₹ Cr |
|---|---|---|---|
| Invoiced 16–23 Nov | 45 | 1,211.270 | 9.14 |
| — received, in app (26–28 Nov) | 14 | 380.880 | 2.87 |
| — received 4 Dec, **not yet in app** | 18 | 491.495 | 3.71 |
| — **not received as of 7 Dec** | **13** | **338.895** | **2.56** |
| Paid (16 Nov, 21 Nov, 23 Nov, 4 Dec) | | | 7.15 |
| **Still due** | 11 (part of 1) | | **1.99** |

| Paid on | Amount | Invoices (row #) | Of which inwarded |
|---|---|---|---|
| 16 Nov | ₹2.00 Cr | 1–10 | 6 |
| 21 Nov | ₹3.50 Cr | 10–27 | 4 |
| 23 Nov | ₹0.15 Cr | 27–28 | 0 |
| 4 Dec | ₹1.50 Cr | 28–35 | 3 |
| Unpaid | ₹1.99 Cr | 35–45 | 1 |

## Invoice by invoice (one table)

Status: "sure"/"likely" = how firmly the 4 Dec receipt is tagged to that invoice (see next section).
† 0.005 MT off the invoice weight. * App shows 28 Oct; real receipt 28 Nov.

| # | Invoice no (ODN) | Thk × width | MT | ₹ L | PO date | Paid | Invoiced | Received | Status | Order → invoice | Invoice → received | Order → received |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26JM2992114147 | 4 × 1500 | 27.455 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-153† | 12 d | 12 d | 24 d |
| 2 | 26JM2992114155 | 5 × 1500 | 27.300 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 3 | 26JM2992114159 | 3 × 1500 | 27.365 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 4 | 26JM2992114161 | 5 × 1500 | 27.340 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-149 | 12 d | 12 d | 24 d |
| 5 | 26JM2992114163 | 4 × 1500 | 28.970 | 21.9 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1026-151* | 12 d | 12 d | 24 d |
| 6 | 26JM2992114183 | 4 × 1500 | 27.450 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 7 | 26JM2992114185 | 3 × 1500 | 27.330 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 26 Nov | In app: TAP-1126-146 | 12 d | 10 d | 22 d |
| 8 | 26JM2992114212 | 4 × 1500 | 27.430 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-150 | 12 d | 12 d | 24 d |
| 9 | 26JM2992114215 | 5 × 1500 | 27.400 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-148 | 12 d | 12 d | 24 d |
| 10 | 26JM2992114218 | 2.5 × 1500 | 27.685 | 20.9 | 4 Nov | 16 Nov + 21 Nov | 16 Nov | 4 Dec | Recd, not in app (sure) | 12 d | 18 d | 30 d |
| 11 | 26JM2992114221 | 5 × 1500 | 27.370 | 20.6 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 12 | 26JM2992114225 | 4 × 1500 | 27.340 | 20.6 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 13 | 26JM2992114233 | 5 × 1500 | 27.375 | 20.6 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 14 | 26JM2992114241 | 4 × 1500 | 27.405 | 20.7 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 15 | 26JM2992114250 | 2.5 × 1500 | 27.405 | 20.7 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (sure) | 12 d | 18 d | 30 d |
| 16 | 26JM2992114256 | 4 × 1500 | 27.415 | 20.7 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 17 | 26JM2992114259 | 2.5 × 1500 | 27.750 | 20.9 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (sure) | 12 d | 18 d | 30 d |
| 18 | 26JM2992115061 | 2.5 × 1500 | 26.955 | 20.3 | 4 Nov | 21 Nov | 17 Nov | 26 Nov | In app: TAP-1126-147 | 13 d | 9 d | 22 d |
| 19 | 26JM2992115062 | 4 × 1500 | 25.780 | 19.4 | 4 Nov | 21 Nov | 17 Nov | 26 Nov | In app: TAP-1126-145 | 13 d | 9 d | 22 d |
| 20 | 26JM2992115063 | 2.5 × 1500 | 26.990 | 20.4 | 4 Nov | 21 Nov | 17 Nov | 26 Nov | In app: TAP-1126-144 | 13 d | 9 d | 22 d |
| 21 | 26JM2992115444 | 4 × 1250 | 27.450 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 22 | 26JM2992115445 | 3 × 1250 | 27.530 | 20.8 | 4 Nov | 21 Nov | 18 Nov | — | **Not received** | 14 d | — | — |
| 23 | 26JM2992115448 | 4 × 1500 | 27.270 | 20.6 | 4 Nov | 21 Nov | 18 Nov | 28 Nov | In app: TAP-1126-155 | 14 d | 10 d | 24 d |
| 24 | 26JM2992115453 | 6 × 1300 | 27.405 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 25 | 26JM2992115456 | 4 × 1250 | 21.460 | 16.2 | 4 Nov | 21 Nov | 18 Nov | — | **Not received** | 14 d | — | — |
| 26 | 26JM2992115460 | 6 × 1300 | 27.425 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 27 | 26JM2992115465 | 4 × 1500 | 26.785 | 20.2 | 4 Nov | 21 Nov + 23 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 28 | 26JM2992115466 | 6 × 1300 | 27.495 | 20.7 | 4 Nov | 23 Nov + 4 Dec | 18 Nov | — | **Not received** | 14 d | — | — |
| 29 | 26JM2992115474 | 4 × 1250 | 27.455 | 20.7 | 4 Nov | 4 Dec | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 30 | 26JM2992115475 | 6 × 1300 | 27.340 | 20.6 | 4 Nov | 4 Dec | 18 Nov | 28 Nov | In app: TAP-1126-154 | 14 d | 10 d | 24 d |
| 31 | 26JM2992115479 | 3 × 1500 | 25.765 | 19.4 | 4 Nov | 4 Dec | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 32 | 26JM2992115483 | 5 × 1500 | 27.295 | 20.6 | 4 Nov | 4 Dec | 18 Nov | 28 Nov | In app: TAP-1126-152 | 14 d | 10 d | 24 d |
| 33 | 26JM2992115484 | 3 × 1500 | 25.795 | 19.5 | 4 Nov | 4 Dec | 18 Nov | 28 Nov | In app: TAP-1126-156 | 14 d | 10 d | 24 d |
| 34 | 26JM2992115487 | 3 × 1500 | 27.350 | 20.6 | 4 Nov | 4 Dec | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 35 | 26JM2992115488 | 4 × 1250 | 27.510 | 20.8 | 4 Nov | 4 Dec, **₹0.7 L due** | 18 Nov | — | **Not received** | 14 d | — | — |
| 36 | 26JM2992115500 | 3 × 1500 | 27.430 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 37 | 26JM2992115506 | 4 × 1250 | 27.530 | 20.8 | 4 Nov | **Unpaid** | 18 Nov | 28 Nov | In app: TAP-1126-157 | 14 d | 10 d | 24 d |
| 38 | 26JM2992115518 | 3 × 1500 | 25.840 | 19.5 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 39 | 26JM2992115519 | 4 × 1250 | 27.450 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 40 | 26JM2992115521 | 3 × 1250 | 27.480 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 41 | 26JM2992115522 | 4 × 1250 | 27.460 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 42 | 26JM2992115523 | 5 × 1500 | 27.290 | 20.6 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 43 | 26JM2992116369 | 3 × 1250 | 23.840 | 18.0 | 4 Nov | **Unpaid** | 19 Nov | — | **Not received** | 15 d | — | — |
| 44 | 26JM2992116392 | 3 × 1250 | 20.770 | 15.7 | 4 Nov | **Unpaid** | 19 Nov | — | **Not received** | 15 d | — | — |
| 45 | 26JM2992118445 | 3 × 1250 | 27.340 | 20.6 | 4 Nov | **Unpaid** | 23 Nov | — | **Not received** | 19 d | — | — |
| | **Total** | | **1,211.270** | **913.7** | | | | | | | | |

## Update — 4 Dec receipt not yet in the app (from the user, 7 Dec)

The plant reports **492 T / 18 coils received 4 Dec**, not yet entered in the app:
2.5 mm 82 T (3) · 3 mm 80 T (3) · 4 mm 191 T (7) · 5 mm 82 T (3) · 6 mm 55 T (2).
Tagged against the 31 "Not inwarded" invoices above by thickness, coil count and total weight (491.495 MT tagged).

| Thk | Told | Tagged rows (#) | Tagged MT | How sure |
|---|---|---|---|---|
| 2.5 | 82 T (3) | 10, 15, 17 | 82.840 | **Certain** — only 3 were pending |
| 3 | 80 T (3) | 3, 31, 34 | 80.480 | Provisional — 3 combinations fit |
| 4 | 191 T (7) | 6, 12, 14, 16, 21, 27, 29 | 191.300 | Provisional — many fit; row 25 (21.46 MT) is ruled out |
| 5 | 82 T (3) | 2, 11, 13 | 82.045 | Provisional — 4 combinations fit |
| 6 | 55 T (2) | 24, 26 | 54.830 | Provisional — 3 combinations fit |

Provisional = among weight-fitting combinations, the oldest invoices were picked. The coil tag / ODN on each
delivery note settles it. For these 18: received 4 Dec, order → received **30 d**, invoice → received 16–18 d.

**Still not received after 4 Dec: 13 coils, 338.895 MT, ₹2.56 Cr** — rows 22, 25, 28, 35, 36, 38, 39, 40, 41, 42,
43, 44, 45 (all invoiced 18–23 Nov). Which 3 mm / 4 mm / 5 mm / 6 mm coils these are moves with the provisional tags.
