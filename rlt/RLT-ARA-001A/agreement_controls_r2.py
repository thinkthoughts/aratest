"""Independent input generator and reference-agreement checks (synthetic)."""
import hashlib
import json
from pathlib import Path
import struct
import sys

def digest(x: object) -> str:
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()).hexdigest()

def tensor(n: float) -> dict:
    return {"shape":[1],"dtype":"float64","device":"cpu","byte_order":"little","data_hex":struct.pack("<d",n).hex()}

def fixture(name: str, base: int, variant: str) -> dict:
    expected={"equal":"holds","different":"violated","sampled":"inconclusive","missing":"inconclusive","conflict":"inconclusive","incomplete":"no_verdict"}[variant]
    return {"id":name,"inputs":[base,base+1],"variant":variant,"expected":expected}

def generate(path: Path) -> None:
    cases=[fixture(f"E{i:02}",i+100,v) for i,v in enumerate(["equal","different","sampled","missing","conflict","incomplete"],1)]
    cases.extend(fixture(f"agreement-{i:02}",i*3+200,["equal","different","sampled","missing"][i%4]) for i in range(64))
    path.write_text(json.dumps(cases,indent=2)+"\n")

def reference(n: int) -> int: return n*2+1
def implementation(n: int, fault: bool) -> int: return n+n+(2 if fault else 1)

def run(path: Path,out: Path) -> None:
    from aratest import InMemoryArtifact, Declaration, CaseBatch, bind, check
    from aratest.claims import Case, Coverage, RelationRegistry, Accumulator
    from aratest.catalog.agreement import AgreementInput, AgreementCase, AgreementDomain, REFERENCE_AGREEMENT
    result=[]
    code_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    for row in json.loads(path.read_text()):
        variant=row["variant"]
        metadata=lambda kind,entry: {"computation_id":kind,"entry_point":entry,
            "provenance":"supplied_implementation" if kind=="candidate" else "official_solution",
            "files":[{"path":"agreement_controls.py","sha256":code_sha}],"configuration_digest":digest({"variant":variant}),
            "source_anchors":[entry]}
        imp,ref=metadata("candidate","agreement_controls:implementation"),metadata("reference","agreement_controls:reference")
        inputs=[]
        for i,n in enumerate(row["inputs"]):
            payload={"tensors":{"x":tensor(n)},"arguments":{},"layouts":{"x":{"strides":[1],"storage_offset":0,"contiguous":True}},"state_ids":{}}
            inputs.append(AgreementInput.model_validate({"input_id":f"i{i}",**payload,"input_digest":digest(payload)}))
        domain_payload={"obligation":"Matches reference on registered inputs.","source_domain":"Two registered integer scalars",
          "preconditions":["Integer inputs representable exactly"],"implementation":imp,"reference":ref,
          "arithmetic":"IEEE 754 binary64","comparison":{"mode":"exact"},"coverage":{"mode":"sampled" if variant=="sampled" else "finite_exhaustive","description":"Two registered scalars",
          "completeness_basis":None if variant=="sampled" else "Explicit population of two scalars","source_anchors":["agreement-fixtures.json"]},
          "inputs":[{"input":i.model_dump(mode="json"),"output_shape":[1],"output_dtype":"float64"} for i in inputs],"environment_digest":digest({"arithmetic":"binary64"})}
        # Canonical domain validated using subject's canonical JSON digest helper only
        # for serialization, not to produce any expected decision.
        from aratest.catalog.agreement import agreement_digest
        dom=AgreementDomain.model_validate({**domain_payload,"registration_digest":agreement_digest(domain_payload)})
        cases=[]
        for i,n in enumerate(row["inputs"]):
            if variant=="missing" and i==1: continue
            vals=[(implementation(n,variant=="different" and i==0),reference(n))]
            if variant=="conflict" and i==0: vals.append((implementation(n,True),implementation(n,True)))
            for c,r in vals:
                v=AgreementCase(registration_digest=dom.registration_digest,input=inputs[i],implementation=dom.implementation,reference=dom.reference,
                    environment_digest=dom.environment_digest,candidate_output=tensor(c),reference_output=tensor(r))
                cases.append(Case[AgreementCase](case_id=f"observation-{len(cases)}",value=v))
        coverage=Coverage(expected=len(cases)+(1 if variant=="incomplete" else 0),obtained=len(cases),complete=variant!="incomplete",reasons=("One producer case unavailable",) if variant=="incomplete" else ())
        batch=CaseBatch[AgreementCase](schema_ref=AgreementCase.case_schema,cases=tuple(cases),coverage=coverage)
        art=InMemoryArtifact.of_claims({"C01":"Matches registered reference."})
        decl=Declaration(claim_id="C01",kind="reference_agreement",domain=dom)
        registry=RelationRegistry([REFERENCE_AGREEMENT])
        bound=bind(decl,art,case_model=AgreementCase,relations=registry)
        checked=check(bound,batch)
        tag=checked.outcome.tag
        partition=None
        if row["id"].startswith("agreement-") and int(row["id"].split("-")[-1])<16 and len(cases)>=2 and variant!="incomplete":
            acc=Accumulator.start(bound)
            for item in reversed(cases):
                acc=acc.add(batch.model_copy(update={"cases":(item,), "coverage":Coverage(expected=1,obtained=1,complete=True)}))
            partition=acc.result().outcome.model_dump(mode="json")
        result.append({**row,"actual":tag,"pass":tag==row["expected"],"outcome":checked.outcome.model_dump(mode="json"),
                       "partition":partition,"fold_reversed":check(bound,batch.model_copy(update={"cases":tuple(reversed(cases))})).outcome.model_dump(mode="json")})
    out.write_text(json.dumps(result,indent=2)+"\n")
    print(sum(r["pass"] for r in result),"/",len(result),"agreement cases")
    sys.exit(0 if all(r["pass"] for r in result) else 1)

if __name__=="__main__":
    if sys.argv[1]=="generate": generate(Path(sys.argv[2]))
    else: run(Path(sys.argv[2]),Path(sys.argv[3]))
