from pathlib import Path
import csv

with Path("data.csv").open(encoding="utf-8") as f:
    table = list(csv.DictReader(f))
rows = [r for r in table if r["segment"]=="General" and r["quarter"]=="2026-Q3"]
negative = []
for r in rows:
    price = float(r["aed_yoy_pct"])/100
    conversion = float(r["fx_yoy_pct"])/100
    translated = ((1+price)*(1+conversion)-1)*100
    assert abs(translated-float(r["local_yoy_pct"])) < 0.0002
    print(r["currency"], round(translated,2))
    if translated<0:
        negative.append(r["currency"])
print("Below zero at the mean rate", negative)
assert set(negative)=={"AUD","BRL","CNY","NOK","ZAR"}
