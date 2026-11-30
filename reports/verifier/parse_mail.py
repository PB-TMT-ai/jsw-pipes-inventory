import sys
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.rows=[]; s.cur=None; s.cell=None; s.intable=0; s.text=[]; s.styles=[]
    def handle_starttag(s,t,a):
        if t=='table': s.intable+=1
        if t=='tr': s.cur=[]
        if t in('td','th'): s.cell=''; s.attrs=dict(a)
        if t=='br' and s.cell is not None: s.cell+=' '
    def handle_endtag(s,t):
        if t in('td','th') and s.cur is not None:
            st=s.attrs.get('style',''); bg=[x for x in st.split(';') if x.startswith('background')]
            s.cur.append((s.cell.strip(), s.attrs.get('colspan'), s.attrs.get('rowspan'), bg[0] if bg else '')); s.cell=None
        if t=='tr': s.rows.append(s.cur); s.cur=None
        if t=='table': s.intable-=1
    def handle_data(s,d):
        if s.cell is not None: s.cell+=d
        elif not s.intable and d.strip(): s.text.append(d.strip())
p=P(); p.feed(open(sys.argv[1]).read())
for r in p.rows: print(r)
print('---TEXT---')
for t in p.text: print(t)
