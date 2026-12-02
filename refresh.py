import argparse, csv, io, json, zipfile, urllib.request, sys
from hashlib import sha256
from html import escape
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--archive',type=Path)
args=p.parse_args()
sys.argv=sys.argv[:1]
URL="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_ST_Reversal_Factor_daily_CSV.zip"
TITLE="Equity reversal: friction sensitivity"
DOC="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_st_rev_factor_daily.html"
NOTES="Published US cross-sectional daily short-term reversal factor, calendar 2010–2025. The deduction is a hypothetical daily drag in basis points; realised turnover, financing, borrow, and impact are unavailable. No current-constituent universe was built: survivorship and point-in-time inputs follow provider construction and were not independently audited. Subperiods are descriptive and not held-out strategy selection. No investment recommendation."
raw=args.archive.read_bytes() if args.archive else urllib.request.urlopen(URL,timeout=40).read()
z=zipfile.ZipFile(io.BytesIO(raw))

import re, statistics
with z.open(z.namelist()[0]) as f:
    daily=[]
    for line in f:
        m=re.match(rb"^(\d{8}),\s*(-?\d+\.\d+)",line)
        if m and 2010<=int(m[1][:4])<=2025 and float(m[2]) not in (-99.99,-999):
            daily.append((int(m[1][:4]),100*float(m[2])))
    result={}
    for key,years in [("2010–2025",(2010,2025)),("2010–2017",(2010,2017)),("2018–2025",(2018,2025))]:
        a=[v for y,v in daily if years[0]<=y<=years[1]]
        assert len(a)>1000
        result[key]={"days":len(a),"gross_mean_bps_per_day":round(statistics.mean(a),4),
                     "gross_stdev_bps_per_day":round(statistics.stdev(a),4),
                     "net_mean_bps_per_day_by_assumed_cost":{str(c):round(statistics.mean(a)-c,4) for c in (0,1,2,5,10)}}

result={"dataset_url":URL,"source_archive_sha256":sha256(raw).hexdigest(),"metrics":result}
formatted=json.dumps(result,indent=2,ensure_ascii=False)
Path("results.json").write_text(formatted+"\n",encoding="utf-8")
Path("index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+escape(TITLE)+'</title><style>body{font:1rem system-ui;margin:auto;padding:1rem;max-width:55rem;background:#ebf1f6;color:#173042}main{background:white;border-radius:12px;padding:1rem}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style><main><h1>'+escape(TITLE)+'</h1><p>'+escape(NOTES)+'</p><p><a href="'+DOC+'">Source methodology</a> | <a href="results.json" download>Download results JSON</a></p><h2>Observed results and provenance</h2><pre>'+escape(formatted)+'</pre></main></html>',encoding="utf-8")
print(TITLE, "success")

