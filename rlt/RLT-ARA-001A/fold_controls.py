"""Eight nontrivial multi-case permutation/partition checks per recorded relation."""
from pathlib import Path
import json
import shutil
import sys
import random

def generate(root: Path,dest: Path) -> None:
    dest.mkdir(exist_ok=False)
    ledger=[]
    for job in json.loads((root/"expectations.json").read_text()):
        name=job["artifact"]
        if not name.startswith("generated-"): continue
        kind=name.removeprefix("generated-")
        folder=dest/name;shutil.copytree(root/name,folder)
        spec=json.loads((folder/"aratest/spec.yaml").read_text())
        picked=[x for x in job["expected"] if x["tag"]!="no_verdict"][:8]
        for ex in picked:
            cl=next(x for x in spec["claims"] if x["claim_id"]==ex["claim"])
            prop=cl["properties"][0]
            if kind in ["consistency","numeric_constraint","reported_count"]:
                metric=cl["claim_id"].removeprefix("C")
                p=folder/f"evidence/tables/t{metric}.md"
                lines=[]
                for line in p.read_text().splitlines():
                    parts=[x.strip() for x in line.strip("|").split("|")]
                    parts.append("B" if parts[-1]=="A" else parts[-1])
                    lines.append("| "+" | ".join(parts)+" |")
                p.write_text("\n".join(lines)+"\n")
                if kind=="consistency": prop["in_scope"].append("B")
                else:
                    member=json.loads(json.dumps(prop["members"][0]).replace('"A"','"B"'))
                    prop["members"].append(member)
        (folder/"aratest/spec.yaml").write_text(json.dumps(spec,indent=2)+"\n")
        ledger.append({"artifact":name,"selected":picked})
    (dest/"fold-expectations.json").write_text(json.dumps(ledger,indent=2)+"\n")

def exercise(root: Path,out: Path) -> None:
    from aratest import bind, check
    from aratest.ara import AraArtifact
    from aratest.claims import RelationRegistry, Coverage, Accumulator
    from aratest.generators import ReportedEvidence
    rng=random.Random(12901)
    registry=RelationRegistry.default()
    rows=[]
    def signature(result) -> dict:
        outcome=result.outcome.model_dump(mode="json")
        if "witnesses" in outcome: outcome["witnesses"]=sorted(outcome["witnesses"],key=lambda x:x["case_id"])
        return {"outcome":outcome,"statistic":result.statistic,"refinement":result.refinement.model_dump(mode="json") if result.refinement else None}
    for job in json.loads((root/"fold-expectations.json").read_text()):
        art=AraArtifact.load(root/job["artifact"])
        for ex in job["selected"]:
            dec=next(x for x in art.declarations() if x.claim_id==ex["claim"])
            route=registry.route(dec.kind)
            bound=bind(dec,art,case_model=route.case_model,relations=registry)
            batch=ReportedEvidence(dec,art,relations=registry).generate()
            original=signature(check(bound,batch))
            cases=list(batch.cases);rng.shuffle(cases)
            reversed_sig=signature(check(bound,batch.model_copy(update={"cases":tuple(reversed(batch.cases))})))
            acc=Accumulator.start(bound)
            for c in cases:
                single=batch.model_copy(update={"cases":(c,),"coverage":Coverage(expected=1,obtained=1,complete=True)})
                acc=acc.add(single)
            merged=signature(acc.result())
            rows.append({"id":ex["id"],"kind":ex["kind"],"cases":len(cases),"expected":ex["tag"],"result":original,
              "reversed":reversed_sig,"partitioned":merged,"pass":len(cases)>=2 and original==reversed_sig==merged and original["outcome"]["tag"]==ex["tag"]})
    out.write_text(json.dumps(rows,indent=2)+"\n")
    print(sum(x["pass"] for x in rows),"/",len(rows))
    sys.exit(0 if all(x["pass"] for x in rows) else 1)

if __name__=="__main__":
    if sys.argv[1]=="generate": generate(Path(sys.argv[2]),Path(sys.argv[3]))
    else: exercise(Path(sys.argv[2]),Path(sys.argv[3]))
