import csv, sys, math, statistics as st
from datetime import date

def analyse(prices):
    if len(prices)<4 or any(x<=0 or not math.isfinite(x) for x in prices): raise ValueError("invalid closes")
    r=[b/a-1 for a,b in zip(prices,prices[1:])]
    # Observe close t and enter at close t+1; P&L from t+1 to t+2.
    signals=[1 if x<0 else 0 if x==0 else -1 for x in r[:-2]]
    pnl=[s*y for s,y in zip(signals,r[2:])]
    turnover=[abs(b-a) for a,b in zip([0]+signals, signals+[0])]
    return {"trading_periods":len(pnl),"one_way_turnover_units":sum(turnover),
            "gross_cumulative_pnl_bps":round(sum(pnl)*10000,3),
            "net_cumulative_pnl_bps":{str(c):round(10000*sum(pnl)-c*sum(turnover),3) for c in (0,2,5,10,20)}}

def load(path):
    rows={}
    with open(path,newline="",encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            key=date.fromisoformat(row.get("observation_date") or row["DATE"])
            if key in rows: raise ValueError("duplicate date")
            v=row["SP500"].strip()
            rows[key]=float(v) if v not in ("",".") else None
    return [v for _,v in sorted(rows.items()) if v is not None]

def selftest():
    d=analyse([100,90,100,110,99])
    assert d["trading_periods"]==2 and d["one_way_turnover_units"]==4 and abs(d["gross_cumulative_pnl_bps"]-2000)<1e-6
    assert d["net_cumulative_pnl_bps"]["5"]==1980

def main():
    import json
    if sys.argv[1]=="--test": selftest(); print("Passed: entry lag, sign, turnover, friction."); return
    print(json.dumps(analyse(load(sys.argv[1])), indent=2))

if __name__=="__main__": main()
