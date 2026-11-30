import re
from collections import defaultdict
def key(name):
    m=re.match(r'CHS (\S+) NB x (\S+)',name)
    if m: return m.group(1),m.group(2)
    m=re.match(r'[SR]HS (\S+) x (\S+)',name); return m.group(1),m.group(2)
def nm(sz,th):
    if 'x' not in sz: return f'CHS {sz} NB x {th}'
    h,b=sz.split('x'); return f"{'SHS' if h==b else 'RHS'} {sz} x {th}"
P={'Hyderabad':'hyderabad','NPMD':'npmd','Tapi':'tapi','Lepakshi':'lepakshi'}
mine={}
for rec in open('mine.txt').read().strip().split(' ; '):
    f=rec.split('|'); mine[(f[0],f[1],f[2])]=f
i23={}
for rec in open('i23.txt').read().strip().split(' ; '):
    f=rec.split('|'); i23[(f[0],f[1],f[2])]=float(f[3])
layers=defaultdict(list)
for rec in open('layers.txt').read().strip().split(' ; '):
    f=rec.split('|'); layers[(f[0],f[1],f[2])].append((int(f[4]),float(f[6])))
# last week's named list
named={}
for l in open('/tmp/claude-0/-home-user-jsw-pipes-inventory/f22c19b2-0ac4-5f1b-8146-da01caf4afda/scratchpad/lw/mail23.txt'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>=8 and re.match(r'(Hyderabad|NPMD|Tapi|Lepakshi) \(',c[0]) and not c[1].startswith('+'):
        named[(P[c[0].split(' ')[0]],)+key(c[1])]=float(c[2])
print('named list',len(named))
assent={'hyderabad':232.9,'npmd':478.9,'tapi':394.7,'lepakshi':171.3}
# per-key current
cur={}
for k,f in mine.items():
    s=float(f[6])
    if s<=0: continue
    b=[float(x) for x in f[8:13]]
    cur[k]=dict(stock=s,b0=b[0],b1=b[1],b2=b[2],b3=b[3],unk=b[4],o30=b[1]+b[2]+b[3],o60=b[2]+b[3],oldest=f[13])
sold={k:min(i23.get(k,0),v) for k,v in named.items()}
print('\n== Summary')
T=defaultdict(float)
for pn,p in P.items():
    ks=[k for k in cur if k[0]==p]
    row=dict(stock=sum(cur[k]['stock'] for k in ks),**{b:sum(cur[k][b] for k in ks) for b in ['b0','b1','b2','b3','unk','o30']})
    inv=sum(v for k,v in sold.items() if k[0]==p)
    for x,v in row.items(): T[x]+=v
    T['inv']+=inv
    print(pn,{x:round(v,3) for x,v in row.items()},'as sent',assent[p],'inv',round(inv,3),f'({round(100*inv/assent[p])}%) still {assent[p]-round(inv,1):.1f}','o60',round(row['b2']+row['b3'],1))
print('Total',{x:round(v,3) for x,v in T.items()}, 'pct',round(100*T['inv']/1277.8))
print('\n== sold per named SKU')
for k,v in sorted(named.items()):
    c=cur.get(k,{})
    print(k,nm(k[1],k[2]),'asSent',v,'i23',i23.get(k,0),'sold',round(sold[k],3),'o30now',round(c.get('o30',0),3))
print('\nTapi invoiced since 23-Nov', round(sum(v for k,v in i23.items() if k[0]=='tapi'),3))
print('Tapi 51-60d stock', round(sum(f for k,L in layers.items() if k[0]=='tapi' for a,f in L if 51<=a<=60),3))
print('\n== Section 3')
order=['Hyderabad','NPMD','Tapi','Lepakshi']
for pr,lab in [(1,'b3'),(2,'b2'),(3,'b1')]:
    print('PRIORITY',pr)
    for pn in order:
        p=P[pn]
        ks=[k for k,c in cur.items() if k[0]==p and (c['b3']>0.0005 if pr==1 else (c['b3']<=0.0005 and c['b2']>0.0005) if pr==2 else (c['b3']<=0.0005 and c['b2']<=0.0005 and c['b1']>0.0005))]
        big=sorted([k for k in ks if cur[k]['o30']>=5],key=lambda k:-cur[k]['o30'])
        small=[k for k in ks if cur[k]['o30']<5]
        def sd(k): return f"{sold[k]:.1f}" if k in named else 'new'
        for k in big:
            c=cur[k]; print(f"{pn} | {nm(k[1],k[2])} | {c['o30']:.1f} | {c['b1']:.1f} | {c['b2']:.1f} | {c['b3']:.1f} | {c['oldest']} | {sd(k)}")
        if small:
            s=lambda b: sum(cur[k][b] for k in small)
            ons=[k for k in small if k in named]
            print(f"{pn} | + {len(small)} smaller | {s('o30'):.1f} | {s('b1'):.1f} | {s('b2'):.1f} | {s('b3'):.1f} | {max(int(cur[k]['oldest']) for k in small)} | {('%.1f'%sum(sold[k] for k in ons)) if ons else 'new'} | {[nm(k[1],k[2])+'=%.3f'%cur[k]['o30'] for k in small]}")
