"""Taza. Offline comparison of a moving Dubai price index and exchange rates."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal, getcontext
import hashlib
import io
from itertools import combinations
import json
from pathlib import Path
from statistics import median
import zipfile

root = Path(__file__).resolve().parent
D = Decimal
getcontext().prec = 34
codes = "AED USD EUR GBP INR CNY JPY CAD AUD CHF SGD HKD PHP PLN SEK NOK ZAR BRL TRY".split()
peg = D("3.6725")
files = {
    "eurofxref-hist.zip":"94a5631a48939beac1bd4478b7982057fa4142902cd9ad2fbfe20ee5abca37bd",
    "rppi.csv":"4c42750a5ffae6d6ba04827620c598d0c5c31e9f3c072fbc2ae47a93edcba385"
}
for name, expected in files.items():
    if hashlib.sha256((root/"inputs"/name).read_bytes()).hexdigest() != expected:
        raise ValueError(name + " checksum")
with (root/"inputs/rppi.csv").open(encoding="utf-8-sig") as f:
    next(f)
    levels = {r["type"]:{q[:4]+"-"+q[4:]:D(v) for q,v in r.items() if q!="type"} for r in csv.DictReader(f) if r["type"] in ("General","Flats","Villas")}
sectors = ["General","Flats","Villas"]
quarters = list(levels["General"])
assert len(quarters)==27 and quarters==sorted(quarters)
daily = defaultdict(list)
with zipfile.ZipFile(root/"inputs/eurofxref-hist.zip") as z:
    feed = csv.DictReader(io.StringIO(z.read("eurofxref-hist.csv").decode("utf-8-sig")))
    for r in feed:
        d = r["Date"]
        q = d[:4]+"-Q"+str((int(d[5:7])-1)//3+1)
        if q not in quarters:
            continue
        # Each country rate is quoted in local units per EUR.
        for c in codes:
            if c=="AED": value = D(1)
            elif c=="USD": value = 1/peg
            else: value = (D(1) if c=="EUR" else D(r[c]))/D(r["USD"])/peg
            daily[q,c].append((d,value))
rates = {}
for key,obs in daily.items():
    obs.sort()
    assert len(obs)==len(set(d for d,v in obs))>=55
    vals=[v for d,v in obs]
    rates[key]=dict(mean=sum(vals)/len(vals),median=median(vals),last=vals[-1])

def pct(x):
    return round(float((x-1)*100),4)+0.0

def price(s,q):
    return levels[s][q]

def change(s,c,a,b,kind="mean"):
    return price(s,b)/price(s,a)*rates[b,c][kind]/rates[a,c][kind]

def table():
    for s in sectors:
        for c in codes:
            for i,q in enumerate(quarters):
                a = quarters[i-4] if i>=4 else None
                value = rates[q,c]["mean"]
                yield dict(segment=s,currency=c,quarter=q,days=len(daily[q,c]),dubai_index=float(price(s,q)),
                           local_per_aed=round(float(value),10),fixed_1m_local=round(float(value*1000000),2),
                           local_index=round(float(change(s,c,quarters[0],q)*100),5),
                           aed_yoy_pct=pct(price(s,q)/price(s,a)) if a else None,
                           fx_yoy_pct=pct(value/rates[a,c]["mean"]) if a else None,
                           local_yoy_pct=pct(change(s,c,a,q)) if a else None,
                           median_yoy_pct=pct(change(s,c,a,q,"median")) if a else None,
                           last_yoy_pct=pct(change(s,c,a,q,"last")) if a else None)

def windows():
    for s in sectors:
        for c in codes:
            for a,b in combinations(quarters,2):
                local = [change(s,c,a,b,k) for k in ("mean","median","last")]
                aed = price(s,b)/price(s,a)
                fx = rates[b,c]["mean"]/rates[a,c]["mean"]
                yield dict(segment=s,currency=c,start=a,end=b,aed_pct=pct(aed),fx_pct=pct(fx),
                           interaction_pp=round(float(100*(aed-1)*(fx-1)),5)+0.0,local_pct=pct(local[0]),
                           median_pct=pct(local[1]),last_pct=pct(local[2]),
                           opposite=int((local[0]-1)*(aed-1)<0),
                           opposite_all=int(all((v-1)*(aed-1)<0 for v in local)))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    check=parser.parse_args().check
    def output(name,data):
        if check:
            if (root/name).read_bytes()!=data.encode():
                raise ValueError(name+" differs")
        else:
            (root/name).write_bytes(data.encode())
    def save(name,rows):
        out=io.StringIO()
        writer=csv.DictWriter(out,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        output(name+".csv",out.getvalue())
    rows=list(table())
    intervals=list(windows())
    assert len(rows)==1539 and len(intervals)==20007
    assert all(abs(r['aed_pct']+r['fx_pct']+r['interaction_pp']-r['local_pct'])<0.0002 for r in intervals)
    assert all(r['local_pct']==r['aed_pct'] for r in intervals if r['currency'] in ('AED','USD'))
    save("data",rows)
    output("records.json",json.dumps(rows,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
    save("intervals",intervals)
    summary=[]
    for s in sectors:
        for c in codes:
            x=[r for r in intervals if r['segment']==s and r['currency']==c]
            annual=[r for r in x if quarters.index(r['end'])-quarters.index(r['start'])==4]
            summary.append(dict(segment=s,currency=c,comparisons=len(x),
                                opposite=sum(r['opposite'] for r in x),
                                opposite_all=sum(r['opposite_all'] for r in x),annual_windows=len(annual),
                                annual_opposite=sum(r['opposite'] for r in annual),
                                annual_opposite_all=sum(r['opposite_all'] for r in annual)))
    save("directions",summary)
    print(len(rows),"quarterly rows,",len(intervals),"comparisons,",len(summary),"direction tests")
if __name__=="__main__":
    main()
