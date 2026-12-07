# HR coils, Nov 2026 — PO, payment, invoice, inward: Hyderabad (Nippon), Tapi, Lepakshi

Supplier for all three: JSW Vijayanagar (via JSW One Distribution). Prepared 7 Dec 2026.

| Plant | PO | PO date |
|---|---|---|
| Hyderabad (Nippon) | SPI-2611031628-748 | 3 Nov |
| Tapi | SPI-2611041131-605 | 4 Nov |
| Lepakshi | SPI-2611031622-264 | 3 Nov (invoice file and PO number; user said 4 Nov — unconfirmed) |

## Summary by plant

| Plant | Invoiced | MT | ₹ Cr | Received, in app | Received 4 Dec, not in app | Not received | Paid | Due |
|---|---|---|---|---|---|---|---|---|
| Hyderabad (Nippon) | 34 | 647.570 | 5.05 | 34 | — | — | ₹4.94 Cr | ₹0.11 Cr |
| Tapi | 45 | 1,211.270 | 9.14 | 14 | 18 (491.495 MT) | **13 (338.895 MT, ₹2.56 Cr)** | ₹7.50 Cr (incl. ₹0.50 Cr opening ledger balance) | ₹1.64 Cr (ledger: ₹1.63 Cr) |
| Lepakshi | 18 | 498.780 | 3.78 | 18 | — | — | Credit invoices (45 d) | ₹3.78 Cr due 29 Dec–3 Jan |
| **Total** | **97** | **2,357.620** | **17.97** | **66** | **18** | **13** | | |

Days (weighted average by MT, min–max):

| Plant | Order → invoice | Invoice → received | Order → received |
|---|---|---|---|
| Hyderabad (Nippon) | 11.1 (7–20) | 6.5 (5–14) | 17.6 (13–32) |
| Tapi | 13.3 (12–19) | 14.3 (9–18) — excludes 13 coils not received | 27.1 (22–30) |
| Lepakshi | 14.4 (11–16) | 0.6 (0–2) | 15.1 (12–17) |

## Payments

| Plant | Paid on | Amount |
|---|---|---|
| Hyderabad (Nippon) | earlier balance / 5 Nov / 12 Nov / 20 Nov | ₹0.04 / 1.50 / 1.80 / 1.60 Cr = ₹4.94 Cr |
| Tapi | opening ledger balance / 16 Nov / 21 Nov / 4 Dec | ₹0.50 / 2.00 / 3.50 / 1.50 Cr = ₹7.50 Cr. The ₹0.15 Cr paid 23 Nov was for TAP-1126-143 (different source) and is excluded |
| Lepakshi | — | Credit invoices, 45 days (due 29 Dec–3 Jan) |

## How it was built — read before relying on it

- **Sources:** the three JSW invoice exports (`Nippon_November_JSW_invoice.xlsx`, `Tapi_JSW_Invoice_Nov.xlsx`,
  `Lepakshi_JSW_invoice_nov.xlsx`); invoice no = **ODN No**. Inward = live `coils` table. Payments as given by the user.
- **Invoice → coil match** by thickness + width + exact net weight (invoices carry no coil number).
  Hyderabad 34/34, Lepakshi 18/18 exact. Tapi 14 matched; † TAP-1126-153 is 0.005 MT off (27.46 vs 27.455).
  Hyderabad rows for HYD-1126-399 / 413 (both 1.6 mm, 19.500 MT) are interchangeable.
- **"Paid" is derived:** each plant's payments applied oldest invoice first (FIFO). Totals are firm; which same-day
  invoice a payment cleared is not. A payment advice naming ODNs overrides this. Hyderabad: if the ₹1.54 Cr balance
  was only the 5 Nov ₹1.5 Cr, due is ₹15.1 L, not ₹11.1 L.
- **Tapi 4 Dec receipt** (492 T / 18 coils, told by the plant, not yet in the app) tagged by thickness, count and
  weight: 2.5 mm is **sure**; 3/4/5/6 mm are **likely** (other combinations also fit; oldest invoices picked).
  The ODN or width on each delivery note settles it.
- Not checked by the `data-verifier` agent.

## For the mail

1. **Tapi — 13 coils (338.895 MT, ₹2.56 Cr) invoiced 18–23 Nov not received** as of 7 Dec.
2. **Tapi — 18 coils received 4 Dec not entered in the app**; the app shows Tapi 491.5 MT short until they are.
3. **Tapi — duplicate removed:** input coil 26369082 (4 × 1500, 28.97 MT) was entered three times. Invoiced once
   (ODN 26JM2992114163). TAP-1126-158 and TAP-1126-159 removed 7 Dec (no slit coils / production against them);
   TAP-1026-151 kept (3 slit coils, 2 productions). Tapi stock in the app is 57.94 MT lower as a result.
4. **Tapi — TAP-1026-151 inward date reads 28 Oct**; it was invoiced 16 Nov, so 28 Nov (*) is used here. Not yet corrected.
5. **Tapi — TAP-1126-143** (23 Nov, 4 × 1250, 19.845 MT) is not on Tapi's invoice file — another PO or supplier.
6. **Tapi — TAP-1126-148** input coil no "23368762" is likely a typo for 26368762.
7. **Lepakshi — LEP-1126-66 (5 mm) and LEP-1126-67 (3 mm) share input coil no 26367407**; different coils, one number mistyped.
8. **Hyderabad — 6 coils (HYD-1226-418 to 423) took 12–14 days** from invoice to inward vs 5 days for the rest.
9. **Hyderabad and Lepakshi — no PO number on any coil** in the app; Tapi likewise for these coils.

## All invoices (one table)

| # | Plant | Invoice no (ODN) | Thk × width | MT | ₹ L | PO date | Paid | Invoiced | Received | Status | Order → invoice | Invoice → received | Order → received |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Hyderabad (Nippon) | 26VJ2900397733 | 4 × 1050 | 19.110 | 14.5 | 3 Nov | Earlier bal. + 5 Nov | 10 Nov | 16 Nov | In app: HYD-1126-411 | 7 d | 6 d | 13 d |
| 2 | Hyderabad (Nippon) | 26VJ2900397716 | 3 × 1050 | 19.090 | 14.5 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | In app: HYD-1126-409 | 7 d | 6 d | 13 d |
| 3 | Hyderabad (Nippon) | 26VJ2900397709 | 4 × 1050 | 17.510 | 13.3 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | In app: HYD-1126-408 | 7 d | 6 d | 13 d |
| 4 | Hyderabad (Nippon) | 26VJ2900397720 | 2.5 × 1050 | 17.165 | 13.0 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | In app: HYD-1126-405 | 7 d | 6 d | 13 d |
| 5 | Hyderabad (Nippon) | 26VJ2900397745 | 3 × 1050 | 19.485 | 14.8 | 3 Nov | 5 Nov | 10 Nov | 16 Nov | In app: HYD-1126-410 | 7 d | 6 d | 13 d |
| 6 | Hyderabad (Nippon) | 26VJ2900399601 | 1.6 × 1050 | 18.280 | 14.7 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | In app: HYD-1126-404 | 8 d | 5 d | 13 d |
| 7 | Hyderabad (Nippon) | 26VJ2900399582 | 1.6 × 1050 | 19.310 | 15.5 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | In app: HYD-1126-401 | 8 d | 5 d | 13 d |
| 8 | Hyderabad (Nippon) | 26VJ2900399587 | 1.6 × 1050 | 19.320 | 15.5 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | In app: HYD-1126-400 | 8 d | 5 d | 13 d |
| 9 | Hyderabad (Nippon) | 26VJ2900399594 | 1.6 × 1050 | 19.590 | 15.8 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | In app: HYD-1126-403 | 8 d | 5 d | 13 d |
| 10 | Hyderabad (Nippon) | 26VJ2900399595 | 1.6 × 1050 | 19.190 | 15.4 | 3 Nov | 5 Nov | 11 Nov | 16 Nov | In app: HYD-1126-402 | 8 d | 5 d | 13 d |
| 11 | Hyderabad (Nippon) | 26VJ2900399605 | 1.6 × 1050 | 19.450 | 15.7 | 3 Nov | 5 Nov + 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-396 | 8 d | 5 d | 13 d |
| 12 | Hyderabad (Nippon) | 26VJ2900399598 | 1.6 × 1050 | 19.075 | 15.4 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-397 | 8 d | 5 d | 13 d |
| 13 | Hyderabad (Nippon) | 26VJ2900399579 | 1.6 × 1050 | 19.410 | 15.6 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-395 | 8 d | 5 d | 13 d |
| 14 | Hyderabad (Nippon) | 26VJ2900399585 | 1.6 × 1050 | 19.060 | 15.3 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-394 | 8 d | 5 d | 13 d |
| 15 | Hyderabad (Nippon) | 26VJ2900399581 | 1.6 × 1050 | 19.210 | 15.5 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-392 | 8 d | 5 d | 13 d |
| 16 | Hyderabad (Nippon) | 26VJ2900399583 | 3 × 1050 | 19.445 | 14.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-391 | 8 d | 5 d | 13 d |
| 17 | Hyderabad (Nippon) | 26VJ2900399603 | 3 × 1050 | 19.460 | 14.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-393 | 8 d | 5 d | 13 d |
| 18 | Hyderabad (Nippon) | 26VJ2900399588 | 1.6 × 1050 | 19.230 | 15.5 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-390 | 8 d | 5 d | 13 d |
| 19 | Hyderabad (Nippon) | 26VJ2900399577 | 1.6 × 1050 | 19.355 | 15.6 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-407 | 8 d | 5 d | 13 d |
| 20 | Hyderabad (Nippon) | 26VJ2900399586 | 1.6 × 1050 | 19.135 | 15.4 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-398 | 8 d | 5 d | 13 d |
| 21 | Hyderabad (Nippon) | 26VJ2900399580 | 1.6 × 1050 | 19.500 | 15.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-399 | 8 d | 5 d | 13 d |
| 22 | Hyderabad (Nippon) | 26VJ2900399589 | 1.6 × 1050 | 19.500 | 15.7 | 3 Nov | 12 Nov | 11 Nov | 16 Nov | In app: HYD-1126-413 | 8 d | 5 d | 13 d |
| 23 | Hyderabad (Nippon) | 26VJ2900399591 | 3 × 1050 | 19.165 | 14.5 | 3 Nov | 12 Nov + 20 Nov | 11 Nov | 16 Nov | In app: HYD-1126-412 | 8 d | 5 d | 13 d |
| 24 | Hyderabad (Nippon) | 26VJ2900399578 | 1.6 × 1050 | 19.280 | 15.5 | 3 Nov | 20 Nov | 11 Nov | 16 Nov | In app: HYD-1126-406 | 8 d | 5 d | 13 d |
| 25 | Hyderabad (Nippon) | 26VJ2900420894 | 4 × 1050 | 17.520 | 13.3 | 3 Nov | 20 Nov | 21 Nov | 26 Nov | In app: HYD-1126-414 | 18 d | 5 d | 23 d |
| 26 | Hyderabad (Nippon) | 26VJ2900421064 | 2.5 × 1050 | 18.160 | 13.8 | 3 Nov | 20 Nov | 21 Nov | 5 Dec | In app: HYD-1226-421 | 18 d | 14 d | 32 d |
| 27 | Hyderabad (Nippon) | 26VJ2900420918 | 4 × 1050 | 19.190 | 14.5 | 3 Nov | 20 Nov | 21 Nov | 26 Nov | In app: HYD-1126-415 | 18 d | 5 d | 23 d |
| 28 | Hyderabad (Nippon) | 26VJ2900422844 | 2 × 1050 | 19.370 | 14.7 | 3 Nov | 20 Nov | 22 Nov | 5 Dec | In app: HYD-1226-422 | 19 d | 13 d | 32 d |
| 29 | Hyderabad (Nippon) | 26VJ2900422855 | 3 × 1050 | 18.900 | 14.3 | 3 Nov | 20 Nov | 22 Nov | 4 Dec | In app: HYD-1226-419 | 19 d | 12 d | 31 d |
| 30 | Hyderabad (Nippon) | 26VJ2900422177 | 3 × 1050 | 19.140 | 14.5 | 3 Nov | 20 Nov | 22 Nov | 5 Dec | In app: HYD-1226-420 | 19 d | 13 d | 32 d |
| 31 | Hyderabad (Nippon) | 26VJ2900422846 | 3 × 1050 | 19.280 | 14.6 | 3 Nov | 20 Nov | 22 Nov | 4 Dec | In app: HYD-1226-418 | 19 d | 12 d | 31 d |
| 32 | Hyderabad (Nippon) | 26VJ2900424713 | 2 × 1050 | 19.310 | 14.6 | 3 Nov | 20 Nov | 23 Nov | 5 Dec | In app: HYD-1226-423 | 20 d | 12 d | 32 d |
| 33 | Hyderabad (Nippon) | 26VJ2900424737 | 3 × 1050 | 19.155 | 14.5 | 3 Nov | 20 Nov | 23 Nov | 28 Nov | In app: HYD-1126-417 | 20 d | 5 d | 25 d |
| 34 | Hyderabad (Nippon) | 26VJ2900424759 | 2 × 1050 | 19.220 | 14.6 | 3 Nov | 20 Nov, **₹11.1 L due** | 23 Nov | 28 Nov | In app: HYD-1126-416 | 20 d | 5 d | 25 d |
| 35 | Tapi | 26JM2992114147 | 4 × 1500 | 27.455 | 20.7 | 4 Nov | Opening bal. | 16 Nov | 28 Nov | In app: TAP-1126-153† | 12 d | 12 d | 24 d |
| 36 | Tapi | 26JM2992114155 | 5 × 1500 | 27.300 | 20.6 | 4 Nov | Opening bal. | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 37 | Tapi | 26JM2992114159 | 3 × 1500 | 27.365 | 20.6 | 4 Nov | Opening bal. + 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 38 | Tapi | 26JM2992114161 | 5 × 1500 | 27.340 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-149 | 12 d | 12 d | 24 d |
| 39 | Tapi | 26JM2992114163 | 4 × 1500 | 28.970 | 21.9 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1026-151* | 12 d | 12 d | 24 d |
| 40 | Tapi | 26JM2992114183 | 4 × 1500 | 27.450 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 41 | Tapi | 26JM2992114185 | 3 × 1500 | 27.330 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 26 Nov | In app: TAP-1126-146 | 12 d | 10 d | 22 d |
| 42 | Tapi | 26JM2992114212 | 4 × 1500 | 27.430 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-150 | 12 d | 12 d | 24 d |
| 43 | Tapi | 26JM2992114215 | 5 × 1500 | 27.400 | 20.7 | 4 Nov | 16 Nov | 16 Nov | 28 Nov | In app: TAP-1126-148 | 12 d | 12 d | 24 d |
| 44 | Tapi | 26JM2992114218 | 2.5 × 1500 | 27.685 | 20.9 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (sure) | 12 d | 18 d | 30 d |
| 45 | Tapi | 26JM2992114221 | 5 × 1500 | 27.370 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 46 | Tapi | 26JM2992114225 | 4 × 1500 | 27.340 | 20.6 | 4 Nov | 16 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 47 | Tapi | 26JM2992114233 | 5 × 1500 | 27.375 | 20.6 | 4 Nov | 16 Nov + 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 48 | Tapi | 26JM2992114241 | 4 × 1500 | 27.405 | 20.7 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 49 | Tapi | 26JM2992114250 | 2.5 × 1500 | 27.405 | 20.7 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (sure) | 12 d | 18 d | 30 d |
| 50 | Tapi | 26JM2992114256 | 4 × 1500 | 27.415 | 20.7 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (likely) | 12 d | 18 d | 30 d |
| 51 | Tapi | 26JM2992114259 | 2.5 × 1500 | 27.750 | 20.9 | 4 Nov | 21 Nov | 16 Nov | 4 Dec | Recd, not in app (sure) | 12 d | 18 d | 30 d |
| 52 | Tapi | 26JM2992115061 | 2.5 × 1500 | 26.955 | 20.3 | 4 Nov | 21 Nov | 17 Nov | 26 Nov | In app: TAP-1126-147 | 13 d | 9 d | 22 d |
| 53 | Tapi | 26JM2992115062 | 4 × 1500 | 25.780 | 19.4 | 4 Nov | 21 Nov | 17 Nov | 26 Nov | In app: TAP-1126-145 | 13 d | 9 d | 22 d |
| 54 | Tapi | 26JM2992115063 | 2.5 × 1500 | 26.990 | 20.4 | 4 Nov | 21 Nov | 17 Nov | 26 Nov | In app: TAP-1126-144 | 13 d | 9 d | 22 d |
| 55 | Tapi | 26JM2992115444 | 4 × 1250 | 27.450 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 56 | Tapi | 26JM2992115445 | 3 × 1250 | 27.530 | 20.8 | 4 Nov | 21 Nov | 18 Nov | — | **Not received** | 14 d | — | — |
| 57 | Tapi | 26JM2992115448 | 4 × 1500 | 27.270 | 20.6 | 4 Nov | 21 Nov | 18 Nov | 28 Nov | In app: TAP-1126-155 | 14 d | 10 d | 24 d |
| 58 | Tapi | 26JM2992115453 | 6 × 1300 | 27.405 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 59 | Tapi | 26JM2992115456 | 4 × 1250 | 21.460 | 16.2 | 4 Nov | 21 Nov | 18 Nov | — | **Not received** | 14 d | — | — |
| 60 | Tapi | 26JM2992115460 | 6 × 1300 | 27.425 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 61 | Tapi | 26JM2992115465 | 4 × 1500 | 26.785 | 20.2 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 62 | Tapi | 26JM2992115466 | 6 × 1300 | 27.495 | 20.7 | 4 Nov | 21 Nov | 18 Nov | — | **Not received** | 14 d | — | — |
| 63 | Tapi | 26JM2992115474 | 4 × 1250 | 27.455 | 20.7 | 4 Nov | 21 Nov | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 64 | Tapi | 26JM2992115475 | 6 × 1300 | 27.340 | 20.6 | 4 Nov | 21 Nov + 4 Dec | 18 Nov | 28 Nov | In app: TAP-1126-154 | 14 d | 10 d | 24 d |
| 65 | Tapi | 26JM2992115479 | 3 × 1500 | 25.765 | 19.4 | 4 Nov | 4 Dec | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 66 | Tapi | 26JM2992115483 | 5 × 1500 | 27.295 | 20.6 | 4 Nov | 4 Dec | 18 Nov | 28 Nov | In app: TAP-1126-152 | 14 d | 10 d | 24 d |
| 67 | Tapi | 26JM2992115484 | 3 × 1500 | 25.795 | 19.5 | 4 Nov | 4 Dec | 18 Nov | 28 Nov | In app: TAP-1126-156 | 14 d | 10 d | 24 d |
| 68 | Tapi | 26JM2992115487 | 3 × 1500 | 27.350 | 20.6 | 4 Nov | 4 Dec | 18 Nov | 4 Dec | Recd, not in app (likely) | 14 d | 16 d | 30 d |
| 69 | Tapi | 26JM2992115488 | 4 × 1250 | 27.510 | 20.8 | 4 Nov | 4 Dec | 18 Nov | — | **Not received** | 14 d | — | — |
| 70 | Tapi | 26JM2992115500 | 3 × 1500 | 27.430 | 20.7 | 4 Nov | 4 Dec | 18 Nov | — | **Not received** | 14 d | — | — |
| 71 | Tapi | 26JM2992115506 | 4 × 1250 | 27.530 | 20.8 | 4 Nov | 4 Dec, **₹7.2 L due** | 18 Nov | 28 Nov | In app: TAP-1126-157 | 14 d | 10 d | 24 d |
| 72 | Tapi | 26JM2992115518 | 3 × 1500 | 25.840 | 19.5 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 73 | Tapi | 26JM2992115519 | 4 × 1250 | 27.450 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 74 | Tapi | 26JM2992115521 | 3 × 1250 | 27.480 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 75 | Tapi | 26JM2992115522 | 4 × 1250 | 27.460 | 20.7 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 76 | Tapi | 26JM2992115523 | 5 × 1500 | 27.290 | 20.6 | 4 Nov | **Unpaid** | 18 Nov | — | **Not received** | 14 d | — | — |
| 77 | Tapi | 26JM2992116369 | 3 × 1250 | 23.840 | 18.0 | 4 Nov | **Unpaid** | 19 Nov | — | **Not received** | 15 d | — | — |
| 78 | Tapi | 26JM2992116392 | 3 × 1250 | 20.770 | 15.7 | 4 Nov | **Unpaid** | 19 Nov | — | **Not received** | 15 d | — | — |
| 79 | Tapi | 26JM2992118445 | 3 × 1250 | 27.340 | 20.6 | 4 Nov | **Unpaid** | 23 Nov | — | **Not received** | 19 d | — | — |
| 80 | Lepakshi | 26JM2992113310 | 3 × 1500 | 31.390 | 23.8 | 3 Nov | Credit (45 d) | 14 Nov | 15 Nov | In app: LEP-1126-63 | 11 d | 1 d | 12 d |
| 81 | Lepakshi | 26JM2992113982 | 5 × 1500 | 29.105 | 22.0 | 3 Nov | Credit (45 d) | 16 Nov | 16 Nov | In app: LEP-1126-64 | 13 d | 0 d | 13 d |
| 82 | Lepakshi | 26JM2992113983 | 5 × 1500 | 29.095 | 22.0 | 3 Nov | Credit (45 d) | 16 Nov | 16 Nov | In app: LEP-1126-65 | 13 d | 0 d | 13 d |
| 83 | Lepakshi | 26JM2992114365 | 5 × 1500 | 28.970 | 21.9 | 3 Nov | Credit (45 d) | 16 Nov | 17 Nov | In app: LEP-1126-66 | 13 d | 1 d | 14 d |
| 84 | Lepakshi | 26JM2992114535 | 3 × 1500 | 27.250 | 20.6 | 3 Nov | Credit (45 d) | 17 Nov | 19 Nov | In app: LEP-1126-76 | 14 d | 2 d | 16 d |
| 85 | Lepakshi | 26JM2992114536 | 3 × 1500 | 27.275 | 20.7 | 3 Nov | Credit (45 d) | 17 Nov | 17 Nov | In app: LEP-1126-67 | 14 d | 0 d | 14 d |
| 86 | Lepakshi | 26JM2992114589 | 3 × 1500 | 27.540 | 20.9 | 3 Nov | Credit (45 d) | 17 Nov | 17 Nov | In app: LEP-1126-68 | 14 d | 0 d | 14 d |
| 87 | Lepakshi | 26JM2992115137 | 2.5 × 1250 | 27.440 | 20.8 | 3 Nov | Credit (45 d) | 18 Nov | 18 Nov | In app: LEP-1126-70 | 15 d | 0 d | 15 d |
| 88 | Lepakshi | 26JM2992115138 | 2.5 × 1250 | 27.450 | 20.8 | 3 Nov | Credit (45 d) | 18 Nov | 18 Nov | In app: LEP-1126-69 | 15 d | 0 d | 15 d |
| 89 | Lepakshi | 26JM2992115155 | 2.5 × 1250 | 27.415 | 20.8 | 3 Nov | Credit (45 d) | 18 Nov | 19 Nov | In app: LEP-1126-75 | 15 d | 1 d | 16 d |
| 90 | Lepakshi | 26JM2992115323 | 3 × 1500 | 27.345 | 20.7 | 3 Nov | Credit (45 d) | 18 Nov | 19 Nov | In app: LEP-1126-72 | 15 d | 1 d | 16 d |
| 91 | Lepakshi | 26JM2992115332 | 3 × 1500 | 26.575 | 20.1 | 3 Nov | Credit (45 d) | 18 Nov | 19 Nov | In app: LEP-1126-71 | 15 d | 1 d | 16 d |
| 92 | Lepakshi | 26JM2992115333 | 3 × 1500 | 27.325 | 20.7 | 3 Nov | Credit (45 d) | 18 Nov | 19 Nov | In app: LEP-1126-73 | 15 d | 1 d | 16 d |
| 93 | Lepakshi | 26JM2992115360 | 2.5 × 1250 | 27.325 | 20.7 | 3 Nov | Credit (45 d) | 18 Nov | 19 Nov | In app: LEP-1126-74 | 15 d | 1 d | 16 d |
| 94 | Lepakshi | 26JM2992115800 | 4 × 1500 | 26.840 | 20.3 | 3 Nov | Credit (45 d) | 19 Nov | 19 Nov | In app: LEP-1126-78 | 16 d | 0 d | 16 d |
| 95 | Lepakshi | 26JM2992115801 | 4 × 1500 | 26.700 | 20.2 | 3 Nov | Credit (45 d) | 19 Nov | 19 Nov | In app: LEP-1126-77 | 16 d | 0 d | 16 d |
| 96 | Lepakshi | 26JM2992116397 | 5 × 1500 | 27.045 | 20.5 | 3 Nov | Credit (45 d) | 19 Nov | 20 Nov | In app: LEP-1126-79 | 16 d | 1 d | 17 d |
| 97 | Lepakshi | 26JM2992116398 | 3 × 1500 | 26.695 | 20.2 | 3 Nov | Credit (45 d) | 19 Nov | 20 Nov | In app: LEP-1126-80 | 16 d | 1 d | 17 d |
| | **Total** | | | **2,357.620** | **1,796.6** | | | | | | | | |
