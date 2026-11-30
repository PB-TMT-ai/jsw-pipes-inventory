import openpyxl, re, json
wb=openpyxl.load_workbook('/tmp/claude-0/-home-user-jsw-pipes-inventory/f22c19b2-0ac4-5f1b-8146-da01caf4afda/scratchpad/lw/book.xlsx',data_only=True)
out=[]
for tab,plant in [('Tapi Surat','tapi'),('Nippon (Hyderabad)','hyderabad')]:
    ws=wb[tab]
    for r in list(ws.iter_rows(values_only=True))[2:]:
        lab,q=r[0],r[1]
        if lab=='Total' or lab is None: continue
        L=lab.split(' ')[0].upper()
        if 'NBX' in L: sz,t=L.split('NBX')
        elif L.startswith('25.4ODX'): sz,t='20',L[7:]
        else:
            h,b,t=L.split('X'); sz=f'{h}x{b}'
        out.append((plant,sz,str(float(t)).rstrip('0').rstrip('.'),q,lab))
json.dump(out,open('/home/user/jsw-pipes-inventory/reports/verifier-2026-11-30/work/stmt.json','w'))
print(len(out), sum(o[3] for o in out if o[0]=='tapi'), sum(o[3] for o in out if o[0]=='hyderabad'))
print("values " + ",".join(f"('{p}','{s}',{t},{q})" for p,s,t,q,_ in out))
