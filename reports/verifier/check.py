import sys, re, decimal
from decimal import Decimal as D, ROUND_HALF_UP
sys.path.insert(0,'.')
# my independent figures (from SQL, this folder's session)
P={'Nippon':dict(phys=714.1416,conf=73.0,nc=145.8,fs=59.0014,wip=60.8087,nnc=23.9899+2,ftl=2,mtd=481.44,s30=481.44,b=(421.3673,105.0301,40.2581,147.4860)),
 'Lepakshi':dict(phys=452.8361,conf=30.0,nc=556.0,fs=59.2250,wip=133.5707,nnc=363.2043,ftl=2,mtd=284.05,s30=284.05,b=(294.8509,96.4150,61.5702,0.0)),
 'NPMD':dict(phys=639.9670,conf=0.824,nc=317.29,fs=30.29,wip=103.4653,nnc=183.5347,ftl=0,mtd=211.50,s30=211.50,b=(108.4346,414.9502,116.5822,0.0)),
 'Tapi':dict(phys=381.0620,conf=75.224,nc=106.121,fs=28.5308,wip=70.8742,nnc=6.7160,ftl=1,mtd=753.06,s30=753.06,b=(73.2136,248.5294,54.8248,4.4942))}
for p in P.values(): p['be']=1000
def comb(names):
    r={k:sum(P[n][k] for n in names) for k in ['phys','conf','nc','fs','wip','nnc','ftl','mtd','s30','be']}
    r['b']=tuple(sum(P[n]['b'][i] for n in names) for i in range(4)); return r
P['South']=comb(['Nippon','Lepakshi']); P['West']=comb(['NPMD','Tapi']); P['All plants']=comb(['Nippon','Lepakshi','NPMD','Tapi'])
R=lambda x: int(D(repr(x)).quantize(D(1),ROUND_HALF_UP))
def row(p):
    oih=p['conf']+p['nc']
    return [p['phys'],oih,p['conf'],p['nc'],p['fs'],p['wip'],p['nnc'],p['ftl'],p['be'],p['mtd'],100*p['mtd']/p['be'],max(0,p['be']-p['mtd']),p['phys']/(p['s30']/30),*p['b']]
exec(open('parse_rows.py').read())
bad=0
for name,cells in rows:
    mine=row(P[name])
    for h,c,m in zip(HDR,cells,mine):
        fv=int(c.replace(',','').replace('%',''))
        flag='' if fv==R(m) else '  <-- MISMATCH'
        near=abs((m%1)-0.5)<0.02
        if flag or near: print(name,h,c,round(m,4),'near .5' if near else '',flag)
        bad+=bool(flag)
    # identity
print('cells checked',sum(len(c) for _,c in rows),'mismatches',bad)
