from html.parser import HTMLParser
class _P(HTMLParser):
    def __init__(s): super().__init__(); s.rows=[]; s.cur=None; s.cell=None
    def handle_starttag(s,t,a):
        if t=='tr': s.cur=[]
        if t in('td','th'): s.cell=''
    def handle_endtag(s,t):
        if t in('td','th'): s.cur.append(s.cell.strip()); s.cell=None
        if t=='tr': s.rows.append(s.cur)
    def handle_data(s,d):
        if s.cell is not None: s.cell+=d
_p=_P(); _p.feed(open('/home/user/jsw-pipes-inventory/reports/Order-Status-Mail-2026-11-30.html').read())
HDR=_p.rows[1]; rows=[(r[0],r[1:]) for r in _p.rows[2:9]]
