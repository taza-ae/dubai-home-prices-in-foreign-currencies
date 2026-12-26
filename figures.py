"""Regenerate three graphics directly from the published CSV tables."""
from pathlib import Path
import csv
from html import escape
import sys
root=Path(__file__).resolve().parent
navy,teal,orange,grey='#10284c','#02776e','#b24115','#506478'
def read(f):
    with (root/f).open() as fp:
        return list(csv.DictReader(fp))
def put(s,x,y,size=22,color=navy,w=400,align='start'):
    buf.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{align}" font-weight="{w}" font-family="Helvetica Neue,Arial,sans-serif" font-size="{size}">{escape(str(s))}</text>')
def segment(x,y,u,v,col,th=1):
    buf.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="{th}"/>')
def page(title,subtitle,height):
    buf.clear()
    buf.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 {height}" width="1260" height="{height}" role="img"><title>{escape(title)}</title><desc>{escape(subtitle)}</desc><rect width="100%" height="100%" fill="white"/>')
    put(title,52,67,40,navy,700)
    put(subtitle,52,112,24,grey)
def save(filename,y,note):
    put(note,52,y-86,20,grey)
    segment(52,y-65,1200,y-65,'#c4d4d8')
    put('Taza   /   taza.ae     •     Dubai Data and Statistics Establishment, ECB statistics and CBUAE',52,y-28,19,teal,700)
    data='\n'.join(buf+['</svg>'])+'\n'
    if '--check' in sys.argv:
        assert (root/filename).read_text()==data
    else:
        (root/filename).write_text(data)
def dot(x,y,c,r):
    buf.append(f'<circle cx="{x:.3f}" cy="{y}" r="{r}" fill="{c}"/>')
buf=[]
a=read('data.csv')
last=[r for r in a if r['quarter']=='2026-Q3' and r['segment']=='General']
page('One housing market, 19 different readings','Dubai residential price index, annual change in each currency, Q3 2026 (%)',1090)
x=lambda v:455+v*36
for g in (-5,0,5,10,15):
    segment(x(g),174,x(g),958,grey if g==0 else '#d4e3e6',2)
    put(g,x(g),160,21,grey,500,'middle')
for i,r in enumerate(sorted(last,key=lambda r:-float(r['local_yoy_pct']))):
    v=float(r['local_yoy_pct'])
    y=198+41*i
    col=navy if r['currency'] in ('AED','USD') else teal if v>0 else orange
    put(r['currency'],52,y+8,23,navy,700)
    segment(x(0),y,x(v),y,col,16)
    dot(x(v),y,col,4)
    put(f'{v:+.2f}',1200,y+7,23,col,700,'end')
save('chart.svg',1090,'Quarterly averages of daily cross rates. AED and USD provide a check on the fixed currency assumption.')
page('A change of sign for Dubai flats','Q3 2025 to Q3 2026, change in the index for flats and villas in selected currencies (%)',746)
for x0,col,name in [(455,teal,'Flats'),(710,orange,'Villas')]:
    dot(x0,165,col,9)
    put(name,x0+20,173,23,col,700)
x=lambda v:530+v*28
for g in [-10,-5,0,5,10,15,20]:
    segment(x(g),230,x(g),614,grey if g==0 else '#d4e3e6',2)
    put(g,x(g),216,20,grey,400,'middle')
for i,c in enumerate(['INR','EUR','GBP','AED','CNY','AUD']):
    y=265+i*64
    u,v=[float(next(r['local_yoy_pct'] for r in a if r['segment']==s and r['currency']==c and r['quarter']=='2026-Q3')) for s in ('Flats','Villas')]
    put(c,52,y+8,23,navy,700)
    segment(x(u),y,x(v),y,'#9fb5c4',4)
    dot(x(u),y,teal,10)
    dot(x(v),y,orange,10)
    put(f'{u:+.2f}',x(u)-19,y+8,22,teal,700,'end')
    put(f'{v:+.2f}',x(v)+19,y+8,22,orange,700)
save('types.svg',746,'Each segment uses its own Dubai price index and the same currency conversion.')
page('How much does the conversion date matter?','Annual Dubai home price changes in Q3 2026 (%) using three exchange rate conventions',732)
put('Currency',55,189,23,navy,700)
for i,name in enumerate(('Mean of days','Median day rate','Final published rate')):
    put(name,485+350*i,189,22,navy,700,'end')
for j,c in enumerate(['SGD','GBP','EUR','INR','AUD','JPY','ZAR']):
    r=next(r for r in last if r['currency']==c)
    y=238+56*j
    segment(52,y-34,1200,y-34,'#d4e3e6')
    put(c,55,y,24,navy,700)
    for i,k in enumerate(('local_yoy_pct','median_yoy_pct','last_yoy_pct')):
        v=float(r[k])
        put(f'{v:+.2f}',485+350*i,y,26,teal if v>0 else orange,700,'end')
save('timing.svg',732,'The Dubai index is held fixed. Singapore dollars change sign with the rate convention.')
page('When exchange rates reverse the headline','Opposite direction to the AED index across 23 overlapping four-quarter windows',800)
x=lambda v:320+v*108
for n in range(8):
    put(n,x(n),182,21,grey,400,'middle')
    segment(x(n),195,x(n),656,'#d4e3e6')
for i,c in enumerate(['PLN','SEK','BRL','CHF','AUD','EUR','GBP','INR','JPY']):
    r=next(r for r in read('directions.csv') if r['segment']=='General' and r['currency']==c)
    t=int(r['annual_opposite'])
    b=int(r['annual_opposite_all'])
    y=224+51*i
    put(c,55,y+8,24,navy,700)
    segment(x(0),y,x(t),y,'#8dc7c5',23)
    segment(x(0),y,x(b),y,navy,23)
    put(f'{b} of {t}',1200,y+8,23,navy,600,'end')
save('directions.svg',800,'Full bar: opposite signs on average rates. Dark bar: also opposite under median and last-day rates.')
