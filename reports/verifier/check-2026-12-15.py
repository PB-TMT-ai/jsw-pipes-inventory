# Independent check of reports/Order-Status-Mail-2026-12-15.html. Figures below come from my own SQL
# on the live DB (15 Dec 2026), not the builder. Compares every printed cell and colour.
import re, sys
from decimal import Decimal as D, ROUND_HALF_UP
from html.parser import HTMLParser
F = '/home/user/jsw-pipes-inventory/reports/Order-Status-Mail-2026-12-15.html'
P = {  # phys, conf(live), nc, from stock, from coil, needs new coil, ftl, mtd, sales30, ageing
 'Nippon':   dict(phys=794.4952, conf=52.55,  nc=5,    fs=0,       wip=5,       nnc=0, ftl=0, mtd=122.23, s30=451.875, b=(450.5603,103.4325,88.3431,152.1592)),
 'Lepakshi': dict(phys=465.7514, conf=53.26,  nc=2.75, fs=2.75,    wip=0,       nnc=0, ftl=0, mtd=78.74,  s30=227.76,  b=(365.8413,45.2177,54.6924,0.0)),
 'NPMD':     dict(phys=558.4628, conf=0,      nc=0,    fs=0,       wip=0,       nnc=0, ftl=0, mtd=154.80, s30=371.36,  b=(150.9769,196.6316,207.1002,3.7541)),
 'Tapi':     dict(phys=620.1632, conf=65.365, nc=39,   fs=26.5802, wip=12.4198, nnc=0, ftl=0, mtd=390.47, s30=995.19,  b=(372.5287,128.6658,114.4744,4.4942)),
}
for p in P.values(): p['be'] = 1000
def comb(ns):
    r = {k: sum(P[n][k] for n in ns) for k in ['phys','conf','nc','fs','wip','nnc','ftl','mtd','s30','be']}
    r['b'] = tuple(sum(P[n]['b'][i] for n in ns) for i in range(4)); return r
P['South'] = comb(['Nippon','Lepakshi']); P['West'] = comb(['NPMD','Tapi']); P['All plants'] = comb(list(P)[:4])
R = lambda x: int(D(repr(x)).quantize(D(1), ROUND_HALF_UP))
def mine(p):
    return [p['phys'], p['conf']+p['nc'], p['conf'], p['nc'], p['fs'], p['wip'], p['nnc'], p['ftl'], p['be'], p['mtd'],
            100*p['mtd']/p['be'], max(0, p['be']-p['mtd']), p['phys']/(p['s30']/30), *p['b']]
def doi_bg(d): return '#C6EFCE' if 7 <= d <= 44 else '#FFEB9C' if 45 <= d <= 60 else '#FFC7CE'
class H(HTMLParser):
    def __init__(s): super().__init__(); s.rows=[]; s.cur=None; s.cell=None
    def handle_starttag(s,t,a):
        if t=='tr': s.cur=[]
        if t in('td','th'): s.cell=''; s.st=dict(a).get('style','')
    def handle_endtag(s,t):
        if t in('td','th'): s.cur.append((s.cell.strip(), s.st)); s.cell=None
        if t=='tr': s.rows.append(s.cur)
    def handle_data(s,d):
        if s.cell is not None: s.cell+=d
h=H(); h.feed(open(F).read())
hdr=[c for c,_ in h.rows[1]]; bad=0; n=0
assert [r[0][0] for r in h.rows[2:]] == ['Nippon','Lepakshi','South','NPMD','Tapi','West','All plants']
for r in h.rows[2:]:
    name=r[0][0]; m=mine(P[name]); cells=r[1:]
    assert len(cells)==len(m)==len(hdr), (name, len(cells))
    for i,((c,st),v) in enumerate(zip(cells,m)):
        n+=1; out=int(c.replace(',','').replace('%',''))
        if out!=R(v): bad+=1; print('MISMATCH',name,hdr[i],c,round(v,4))
        if abs(v%1-0.5)<0.02: print('near .5:',name,hdr[i],round(v,4))
    d=R(m[12]); bg=re.search(r'background:(#\w+)',cells[12][1]).group(1)
    if bg!=doi_bg(d): bad+=1; print('COLOUR doi',name,bg,doi_bg(d))
    red90 = '#FFC7CE' in cells[16][1]
    if red90 != (m[16]>=0.5): bad+=1; print('COLOUR 90+',name,red90)
    # M5 identity: From stock + From coil + Needs new coil = Non-confirmed
    p=P[name]; assert abs(p['fs']+p['wip']+p['nnc']-p['nc'])<1e-6, name
txt=open(F).read()
for s in ['invoices, production and orders to 14 Dec 2026','No full truck can be loaded today.','Sales vs BE (Dec)']:
    if s not in txt: bad+=1; print('MISSING TEXT',s)
print('cells checked',n,'+ 14 colours + 3 text lines; discrepancies',bad)
