"""Generate synthetic controls and expected answers without importing the subject."""
from fractions import Fraction as Q
from pathlib import Path
import json
import random
import sys

root = Path(sys.argv[1])
root.mkdir(parents=True, exist_ok=False)
rng = random.Random(261030495)
tests: list[dict] = []

def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")

def mark(a: str, b: str, bound: Q = Q(0), strict: bool = True) -> str:
    """Exact interval difference; decimal strings have fixed 1/10 quantum."""
    center = Q(a) - Q(b)
    lo, hi = center - Q(1,10), center + Q(1,10)
    if lo > bound if strict else lo >= bound:
        return "holds"
    if hi <= bound if strict else hi < bound:
        return "violated"
    return "inconclusive"

def aggregate(marks: list[str]) -> str:
    return "violated" if "violated" in marks else "inconclusive" if "inconclusive" in marks else "holds"

def cell(x: int) -> str:
    return f"{x//10}.{x%10}"

def claims_line(cid: str, statement: str, conditions: str | None = None) -> str:
    return "\n".join([f"## {cid}: synthetic audit", f"- **Statement**: {statement}",
        *([f"- **Conditions**: {conditions}"] if conditions else []),
        "- **Status**: testing", "- **Falsification criteria**: The declared comparison fails.",
        "- **Proof**: evidence/tables/values.md", "- **Tags**: audit"])

def artifact(name: str, cases: list[dict], expected_exit: int | None = None,
             mutation: str | None = None) -> None:
    folder = root / name
    (folder / "aratest").mkdir(parents=True)
    (folder / "logic").mkdir()
    (folder / "evidence/tables").mkdir(parents=True)
    claims, mappings, specs, expectations = [], {}, [], []
    for i, case in enumerate(cases, 1):
        cid, metric = f"C{i:03}", f"metric{i:03}"
        filepath = f"evidence/tables/t{i:03}.md"
        table = case["table"]
        (folder / filepath).write_text(table)
        mapping = {"metric": {"name": metric}, "axes": case["axes"]}
        if case.get("include_counts"): mapping["include_counts"] = True
        mappings[filepath]=mapping
        prop=json.loads(json.dumps(case["property"]).replace("METRIC",metric))
        claims.append(claims_line(cid, case.get("statement","The treatment meets the declared property."),case.get("conditions")))
        specs.append({"claim_id":cid,"properties":[prop]})
        expectations.append({"id":case["id"],"claim":cid,"tag":case["expected"],"kind":prop["kind"]})
    spec={"format_version":7,"evidence":mappings,"claims":specs}
    if mutation=="invalid_version": spec["format_version"]=6
    if mutation=="traversal": spec["evidence"]={"../escape.md":next(iter(mappings.values()))}
    if mutation=="undeclared": claims.append(claims_line("C999","A separate untested claim."))
    if mutation=="duplicate_claim": claims.append(claims[0])
    spec_text=json.dumps(spec,indent=2)
    if mutation=="duplicate_yaml": spec_text=spec_text.replace('"format_version": 7,','"format_version": 7, "format_version": 7,',1)
    (folder/"logic/claims.md").write_text("# Claims\n\n"+"\n\n".join(claims)+"\n")
    (folder/"aratest/spec.yaml").write_text(spec_text+"\n")
    tests.append({"artifact":name,"expected":expectations,"expected_exit":expected_exit,
                  "mutation":mutation})

def table(columns: list[str], rows: list[list[str]]) -> str:
    return "| "+" | ".join(columns)+" |\n| "+" | ".join(["---"]*len(columns))+" |\n"+"".join("| "+" | ".join(r)+" |\n" for r in rows)

def pair_case(id: str, kind: str, a: str, b: str, extra: str | None = None, 
              condition: str | None = None, want: str | None = None) -> dict:
    prop={"kind":kind,"metric":"METRIC","over":"dataset","in_scope":["A"],"comparator":"gt"}
    rows=[["Ours",a],["Base",b]]
    cols=["Method","A"]
    if kind=="comparative":
        prop.update(subject={"method":"Ours"},reference={"method":"Base"},widen=["B"])
        cols.append("B");rows[0].append("1.0");rows[1].append("3.0")
    else:
        prop["treatment"]={"method":"Ours"}
        if kind=="best_baseline_consistency":
            prop["baseline_axis"]="method"
            rows.append(["Other",extra or b])
        else: prop["baseline"]={"method":"Base"}
    return {"id":id,"table":table(cols,rows),"axes":{"Method":"method","column":"dataset"},
            "property":prop,"expected":want or mark(a,b),"conditions":condition}

def compound(id: str, a: str,b: str,ida: str,idb: str, expect: str|None=None) -> dict:
    p={"kind":"compound_consistency","metric":"METRIC","over":"dataset","in_scope":["A"],
       "treatment":{"method":"Ours"},"baseline":{"method":"Base"},"comparator":"gt",
       "group":"model","groups":["G","H"],"id_value":"ID","id_comparator":"ge","id_tolerance":0.5}
    return {"id":id,"table":table(["Model","Method","A","ID"],
            [["G","Ours",a,ida],["G","Base",b,idb],["H","Ours","8.0","8.0"],["H","Base","2.0","8.0"]]),
            "axes":{"Model":"model","Method":"method","column":"dataset"},
            "property":p,"expected":expect or aggregate([mark(a,b),mark(ida,idb,Q(-1,2),False)])}

def operand(method: str, dataset: str="A") -> dict:
    return {"metric":"METRIC","at":{"method":method,"dataset":dataset}}

def numeric(id: str, a: str,b: str, op: str, pred: dict, exp: str,
            mean: bool=False) -> dict:
    operands=[{"subject":operand("Ours")}]
    if op!="value": operands[0]["reference"]=operand("Base")
    if mean: operands.append({"subject":operand("Base")})
    term={"operation":op,"operands":operands}
    if mean: term["reduction"]="mean"
    p={"kind":"numeric_constraint","unit":"points","members":[{"member_id":"A","left":term}],"predicate":pred}
    return {"id":id,"table":table(["Method","A"],[["Ours",a],["Base",b]]),
        "axes":{"Method":"method","column":"dataset"},"property":p,"expected":exp}

def count(id: str,num: int,den: int,required: int,target: int,exp: str|None=None,missing: bool=False) -> dict:
    p={"kind":"reported_count","members":[{"member_id":"A","selector":operand("Ours"),"denominator":required}],
       "predicate":{"comparator":"eq","target":target}}
    return {"id":id,"table":table(["Method","A"],[["Ours","—" if missing else f"{num} / {den}"]]),
        "axes":{"Method":"method","column":"dataset"},"property":p,"include_counts":True,
        "expected":exp or ("no_verdict" if den!=required or missing else "holds" if num==target else "violated")}

def bound(x: float=0) -> dict:
    return {"mode":"bound","comparator":"gt","threshold":x}

def rounded(target: float,quantum: float=.1) -> dict:
    return {"mode":"rounded","target":target,"quantum":quantum}

# Unique values per group; fixed partition by index, not subject result.
for kind in ["consistency","comparative","compound_consistency","best_baseline_consistency","numeric_constraint","reported_count"]:
    cases=[]
    for i in range(64):
        j=i%4; base=200+3*i; delta=[21,-21,0,10][j]
        a,b=cell(base+delta),cell(base)
        id=f"{kind}-{i:02}"
        if kind=="consistency": c=pair_case(id,kind,a,b)
        elif kind=="comparative":
            cond=["All datasets.","All datasets.","A is evaluated; B is also named.","All datasets except B."][j]
            # For j=3, in-scope positive, outside failure explicitly excluded.
            c=pair_case(id,kind,a,b,condition=cond,want=["violated","violated","inconclusive","holds"][j])
        elif kind=="compound_consistency": c=compound(id,a,b,cell(base),cell(base))
        elif kind=="best_baseline_consistency":
            other=cell(base+8)
            c=pair_case(id,kind,a,b,extra=other,want=aggregate([mark(a,b),mark(a,other)]))
        elif kind=="numeric_constraint": c=numeric(id,a,b,"difference",bound(),mark(a,b))
        else: c=count(id,i,100,100 if j!=2 else 101,i if j==0 else i+1,missing=j==3)
        cases.append(c)
    artifact("generated-"+kind,cases)
# Mandatory boundary suite. Each group has precise, declared expected tags.
cs=[
pair_case("N01","consistency","6.0","2.0"),
pair_case("N02","consistency","2.0","6.0"),
pair_case("N03","consistency","2.0","2.0"),
pair_case("N04","comparative","6.0","2.0",condition="All datasets except B.",want="holds"),
pair_case("N05","comparative","6.0","2.0",condition="All datasets.",want="violated"),
pair_case("N06","comparative","6.0","2.0",condition="A is evaluated; B is also named.",want="inconclusive"),
compound("N07","6.0","2.0","4.0","4.0"),
compound("N08","2.0","6.0","4.0","4.0"),
compound("N09","6.0","2.0","2.0","4.0"),
pair_case("N10","best_baseline_consistency","6.0","2.0","3.0",want="holds"),
pair_case("N11","best_baseline_consistency","6.0","2.0","7.0",want="violated"),
pair_case("N12","best_baseline_consistency","6.0","2.0","6.0",want="inconclusive"),
numeric("N13","6.0","2.0","difference",bound(),"holds"),
numeric("N14","2.0","6.0","difference",bound(),"violated"),
numeric("N15","1.101","9.0","value",rounded(1.1),"holds"),
numeric("N16","1.0","1.2","value",rounded(1.1),"inconclusive",mean=True),
numeric("N17","1.1","9.0","value",rounded(1.1),"holds"),
numeric("N19","1.0","0.0","ratio",bound(),"inconclusive"),
numeric("N20","2.3","9.0","value",rounded(1.1),"violated"),
count("N21",2,25,25,2),count("N22",3,25,25,2),count("N23",2,25,20,2),count("N24",2,25,25,2,missing=True)]
artifact("boundary",cs)
artifact("offgrid",[numeric("N18","1.0","9.0","value",rounded(1.05),"invalid")],2)
# Parser/gate checks on isolated inputs.
def good(id: str) -> dict: return pair_case(id,"consistency","6.0","2.0")
for id, mut in [("G01","duplicate_yaml"),("G02","duplicate_claim"),("G03","invalid_version"),("G05","traversal")]:
    artifact(id,[good(id)],2,mut)
artifact("G04",[pair_case("G04","consistency","—","2.0",want="no_verdict")],4)
artifact("G06",[pair_case("G06","consistency","≈6.0","2.0",want="inconclusive")],4)
artifact("G07",[pair_case("G07","consistency","6.0%","2.0",want="inconclusive")],4)
g=good("G08");g["table"]=g["table"].replace("6.0","**6.0**");artifact("G08",[g],0)
g=good("G09");g["table"]=g["table"].replace("Ours","Temp").replace("Base","Ours").replace("Temp","Base");g["expected"]="violated";artifact("G09",[g],1)
bad=numeric("G10-invalid","1.0","9.0","value",rounded(1.05),"invalid")
artifact("G10",[good("G10-valid"),bad],2)
g=good("G11");g["property"]={"kind":"made_up_kind"};g["expected"]="no_verdict";artifact("G11",[g],4)
artifact("G12",[good("G12")],0,"undeclared")
write_json(root/"expectations.json",tests)
