# ── FTL trucks → Excel: which SKU goes on which full 25 MT truck (rules P19, P20) ──
# Renders the `extra.<plant>.ftl.byDist[].lines` of the JSON from scripts/plant-order-inventory.mjs,
# so the sheet carries exactly the trucks the order status mail counts in its FTL column.
#
# Usage: python3 -I scripts/plant-order-inventory-ftl-xlsx.py summary.json out.xlsx --data-to "…"
import json, argparse, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

ap = argparse.ArgumentParser()
ap.add_argument('summary'); ap.add_argument('out'); ap.add_argument('--data-to', required=True)
a = ap.parse_args()
s = json.load(open(a.summary))
asof = datetime.date.fromisoformat(s['date'])

thin = Side(style='thin', color='999999'); box = Border(left=thin, right=thin, top=thin, bottom=thin)
HDR = PatternFill('solid', fgColor='DDEBF7'); SUB = PatternFill('solid', fgColor='F2F2F2'); ALL = PatternFill('solid', fgColor='D9D9D9')
bold = Font(bold=True)
MT = '#,##0.00'

wb = Workbook(); ws = wb.active; ws.title = 'FTL trucks'
ws['A1'] = f'P&T full-truck (25 MT) loads from finished stock – as of {asof.strftime("%d %b %Y")}'; ws['A1'].font = Font(bold=True, size=13)
ws['A2'] = f'Data: {a.data_to}. MT. One distributor and one plant per truck; 24 MT or more counts as a full truck.'
cols = ['Plant', 'Truck', 'Distributor', 'Section', 'Size', 'Thickness (mm)', 'Order no.', 'Order date', 'Order type', 'MT']
ws.append([]); ws.append(cols)
for c in ws[4]: c.font = bold; c.fill = HDR; c.border = box; c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)


def put(vals, fill=None, font=None):
    ws.append(vals)
    for c in ws[ws.max_row]:
        c.border = box
        if fill: c.fill = fill
        if font: c.font = font
    ws.cell(ws.max_row, 10).number_format = MT


plant_name = {r['plantId']: r['plant'].split(' (')[0] for r in s['rows']}
grand, trucks_all, leftover = 0.0, 0, []
for pid, x in s['extra'].items():
    n = 0
    for d in x['ftl']['byDist']:
        if d['trucks'] == 0: continue
        for t in range(1, d['trucks'] + 1):
            n += 1
            # one row per SKU × order line × order type on this truck (a line split at a truck boundary is merged back per truck)
            agg = {}
            for l in d['lines']:
                if l['truck'] != t: continue
                k = (l['section'], l['size'], l['thickness'], l['orderId'], l['date'][:10], l['tier'])
                agg[k] = agg.get(k, 0) + l['mt']
            tot = 0.0
            for (sec, size, thk, oid, dt, tier), mt in agg.items():
                put([plant_name[pid], f'{plant_name[pid]}-{n}', d['name'], sec or '-', size, thk if thk is not None else '-', oid,
                     datetime.date.fromisoformat(dt), 'Confirmed' if tier == 0 else 'Non-confirmed', round(mt, 3)])
                ws.cell(ws.max_row, 8).number_format = 'dd-mmm-yy'
                tot += mt
            put(['', f'{plant_name[pid]}-{n}', 'Truck total', '', '', '', '', '', '', round(tot, 3)], SUB, bold)
            grand += tot
        rest = sum(l['mt'] for l in d['lines'] if l['truck'] is None)
        if rest > 0.0005: leftover.append(f'{plant_name[pid]} – {d["name"]} {rest:.1f} MT')
    trucks_all += n
put(['All plants', f'{trucks_all} truck' + ('s' if trucks_all != 1 else ''), '', '', '', '', '', '', '', round(grand, 3)], ALL, bold)

r = ws.max_row + 2
notes = ['Non-confirmed orders only. Confirmed orders take their stock first; the rest of a size goes to its Non-confirmed lines, '
         'oldest order date first. A truck is filled in that order up to 25 MT, a line split across two trucks where it crosses 25 MT.',
         'Size = section + size + thickness from the SKU master; the ERP code and length are not split.']
if leftover:
    notes.append('Left over after these full trucks (stock-backed, not a full truck): ' + '; '.join(leftover) + '.')
for i, t in enumerate(notes): ws.cell(r + i, 1, t)

for col, w in zip('ABCDEFGHIJ', [11, 12, 44, 9, 12, 14, 17, 12, 15, 10]): ws.column_dimensions[col].width = w
ws.freeze_panes = 'A5'
wb.save(a.out)
print(f'wrote {a.out}: {trucks_all} trucks, {grand:.2f} MT')
