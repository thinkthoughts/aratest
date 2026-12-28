"""Recalculate the exact intervals from the separately transcribed source cells."""
import json
from fractions import Fraction as Q
from pathlib import Path
import sys

def interval(s: str) -> tuple[Q,Q]:
    q=Q(1,10**len(s.split(".")[1])) if "." in s else Q(1)
    return Q(s)-q/2,Q(s)+q/2

def main() -> None:
    source=json.loads(Path(sys.argv[1]).read_text())
    for row in source["rows"]:
        a,b=row["candidate"],row["baseline"]
        if isinstance(a,str):
            al,ah=interval(b); bl,bh=interval(a)
            lo,hi=al/bh,ah/bl
            point=Q(b)/Q(a)
        else:
            n=len(a)
            point=sum((Q(x)-Q(y) for x,y in zip(a,b,strict=True)),Q(0))/n
            lo=sum((interval(x)[0]-interval(y)[1] for x,y in zip(a,b,strict=True)),Q(0))/n
            hi=sum((interval(x)[1]-interval(y)[0] for x,y in zip(a,b,strict=True)),Q(0))/n
        tlo,thi=interval(row["reported"])
        assert [str(lo),str(hi)]==row["interval"] and str(point)==row["point"]
        assert hi<tlo or lo>thi
        print(row["source"],row.get("model",row.get("dataset")),point,lo,hi)
if __name__=="__main__": main()
