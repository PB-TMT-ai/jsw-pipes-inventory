import openpyxl, re
W='/home/user/jsw-pipes-inventory/reports/SKU-Ageing-Actual-2026-11-30.xlsx'
mine={}
for rec in open('mine.txt').read().strip().split(' ; '):
    f=rec.split('|'); mine[(f[0],f[1],f[2])]=f
def key(name):
    m=re.match(r'CHS (\S+) NB x (\S+)',name)
    if m: return m.group(1),m.group(2)
    m=re.match(r'[SR]HS (\S+) x (\S+)',name); return m.group(1),m.group(2)
def nm(sz,th):
    if 'x' not in sz: return f'CHS {sz} NB x {th}'
    h,b=sz.split('x'); return f"{'SHS' if h==b else 'RHS'} {sz} x {th}"
wb=openpyxl.load_workbook(W,data_only=True)
bad=[]; n=0
def cmpv(tab,sku,field,o,m,tol=0.0015):
    global n; n+=1
    if m in ('-',None,''): mv=None
    else: mv=float(m) if field not in ('Last production',) else m
    if field=='Last production':
        if (o or None)!=(None if m=='-' else m): bad.append((tab,sku,field,o,m))
        return
    if o is None and mv is None: return
    if o is None or mv is None or abs(float(o)-mv)>tol: bad.append((tab,sku,field,o,m))
rolled={'Hyderabad (rolled)':'hyderabad','Tapi (rolled)':'tapi'}
system={'NPMD (system)':'npmd','Lepakshi (system)':'lepakshi'}
seen=set(); sums={}
for tab,pl in rolled.items():
    for r in list(wb[tab].iter_rows(values_only=True))[2:]:
        if r[0]=='Total': tot=r; continue
        sz,th=key(r[0]); k=(pl,sz,th); seen.add(k); f=mine.get(k)
        if not f: bad.append((tab,r[0],'row','present','not in my data')); continue
        if r[0]!=nm(sz,th): bad.append((tab,r[0],'name',r[0],nm(sz,th)))
        for i,fld,j,tol in [(2,'stmt',3,.0015),(3,'p23',4,.0015),(4,'i23',5,.0015),(5,'stock',6,.0015),(6,'book',7,.0015),(7,'0-30',8,.0015),(8,'31-60',9,.0015),(9,'61-90',10,.0015),(10,'90+',11,.0015),(11,'unk',12,.0015),(12,'oldest',13,0),(13,'wavg',14,.051),(14,'Last production',15,0)]:
            cmpv(tab,r[0],fld,r[i],f[j],tol)
for tab,pl in system.items():
    for r in list(wb[tab].iter_rows(values_only=True))[2:]:
        if r[0]=='Total': continue
        sz,th=key(r[0]); k=(pl,sz,th); seen.add(k); f=mine.get(k)
        if not f: bad.append((tab,r[0],'row','present','not in my data')); continue
        for i,fld,j,tol in [(1,'stock',6,.0015),(2,'0-30',8,.0015),(3,'31-60',9,.0015),(4,'61-90',10,.0015),(5,'90+',11,.0015),(6,'oldest',13,0),(7,'wavg',14,.051),(8,'Last production',15,0)]:
            cmpv(tab,r[0],fld,r[i],f[j],tol)
        if float(f[12])>0.0005: bad.append((tab,r[0],'age unknown (not shown)',None,f[12]))
bz=set()
for r in list(wb['Below zero'].iter_rows(values_only=True))[2:]:
    pl=r[0].lower(); sz,th=key(r[1]); k=(pl,sz,th); bz.add(k); f=mine.get(k)
    if not f: bad.append(('Below zero',r[1],'row','present','not in my data')); continue
    cmpv('Below zero',f'{r[0]} {r[1]}','balance',r[2],f[6])
for k,f in mine.items():
    s=float(f[6])
    if s>0 and k not in seen: bad.append(('missing positive',k,'stock',None,s))
    if s<0 and k not in bz: bad.append(('missing below-zero',k,'stock',None,s))
print('compared',n); 
for b in bad: print(b)
