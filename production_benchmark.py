"""Summarize independently reviewed first attempts with a Wilson interval."""
import csv
import math
from pathlib import Path


def summarize(path):
    counts={}
    seen=set()
    with Path(path).open(encoding="utf-8-sig",newline="") as stream:
        for row in csv.DictReader(stream):
            key=(row["case_id"].strip(),row["department"].strip())
            if not all(key) or key in seen:raise ValueError("Use unique case and department pairs")
            seen.add(key)
            if row["result"] not in ("pass","fail","pending"):raise ValueError("Unknown review result")
            if row["result"]!="pending" and not row["evidence"].strip():
                raise ValueError("Record the artifact or review for each verdict")
            bucket=counts.setdefault(key[1],dict.fromkeys(("pass","fail","pending"),0))
            bucket[row["result"]]+=1
    if not counts:raise ValueError("Supply reviewed cases")
    for bucket in counts.values():
        n=bucket["pass"]+bucket["fail"]
        bucket["reviewed"]=n
        bucket["pass_pct"]=None
        bucket["lower_95_pct"]=None
        if n:
            p=bucket["pass"]/n
            z=1.96
            bucket["pass_pct"]=round(100*p,2)
            bucket["lower_95_pct"]=round(100*(p+z*z/(2*n)-z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n),2)
    return counts
