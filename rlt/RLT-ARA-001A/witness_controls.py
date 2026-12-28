"""Record replay and externally pinned raw-byte integrity controls."""
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

source, out, cli = map(Path, sys.argv[1:])
out.mkdir(parents=True,exist_ok=False)
results=[]
def sha(raw: bytes) -> str: return hashlib.sha256(raw).hexdigest()
def write(path: Path, obj: object) -> None: path.write_text(json.dumps(obj,indent=2)+"\n")
def cmd(name: str, args: list[str]) -> tuple[int,dict]:
    p=subprocess.run([str(cli),*args],capture_output=True,text=True,timeout=90,check=False,cwd=out)
    (out/f"{name}.stdout.json").write_text(p.stdout)
    (out/f"{name}.stderr.txt").write_text(p.stderr)
    (out/f"{name}.exit").write_text(str(p.returncode)+"\n")
    try: return p.returncode,json.loads(p.stdout)
    except json.JSONDecodeError: return p.returncode,{}

def replay(name: str,path: Path) -> tuple[str,dict]:
    rc,d=cmd(name,["replay",str(path),"--format","json"])
    rec=d.get("records",[{}])[0]
    if rc==3 or rec.get("error"): return "refused",rec
    c=rec.get("checks",[{}])[0]
    if c.get("digest_drift") or not c.get("matches"): return "drift",c
    return "matched",c

def add(name: str,passed: bool,**details: object) -> None:
    results.append({"id":name,"pass":passed,**details})

fixture=out/"artifact"
shutil.copytree(source,fixture)
rc,d=cmd("original-check",["test",str(fixture),"--claim","C014","--records-dir",str(out/"records"),"--format","json"])
assert rc==1
rec=next((out/"records").glob("*.json"))
original=rec.read_bytes(); pinned=sha(original)
write(out/"external-manifest.json",{"record_sha256":pinned,"filename":rec.name})
manifest_pin=sha((out/"external-manifest.json").read_bytes())
(out/"manifest-pin.sha256").write_text(manifest_pin+"  external-manifest.json\n")
native,c=replay("W01",rec)
add("W01",native=="matched" and c["recomputed_outcome"]["tag"]=="violated",native=native)
# Take original artifact physically out of replay cwd.
shutil.move(fixture,out/"artifact-offline")
native,c=replay("W02",rec)
add("W02",native=="matched" and c["recomputed_outcome"]["tag"]=="violated",native=native)
data=json.loads(original)
original_check=data["checks"][0]
wit=original_check["outcome"]["witnesses"][0]
detail=json.loads(wit["detail"])
interval=[Fraction(x) for x in detail["comparison_interval"]]
# Independently derive the range of 2.0 minus 6.0 with 0.1 quantum.
expected=[Fraction(-41,10),Fraction(-39,10)]
actual_cells=original_check["inputs"]["binding"]["measurements"]
add("W03",interval==expected and wit["case_id"]=="A" and {m["source"]["raw"] for m in actual_cells}=={"2.0","6.0"},
    interval=[str(x) for x in interval],raw=[m["source"]["raw"] for m in actual_cells],witness=wit["case_id"])
# Mutations use observed schema, never overwrite original.
def mutate(i: str, change, expected_native: set[str]) -> None:
    changed=deepcopy(data); change(changed); p=out/f"{i}.json";write(p,changed)
    native,_=replay(i,p)
    external=sha(p.read_bytes())!=pinned
    add(i,external and native in expected_native,native=native,manifest_refused=external)
mutate("W04",lambda x:x["checks"][0].update(outcome={"tag":"holds"}),{"drift","refused"})
mutate("W05",lambda x:x["checks"][0]["outcome"]["witnesses"][0].update(detail="altered witness"),{"drift","refused"})
mutate("W06",lambda x:x["checks"][0]["batch"]["cases"][0]["value"].update(member_id="other"),{"drift","refused"})
# Declaration alone is not binding: replay is allowed to match if it recomputes saved binding.
mutate("W07",lambda x:x["checks"][0]["inputs"]["declaration"]["domain"]["predicate"].update(threshold=100),{"matched","drift","refused"})
mutate("W08",lambda x:x["checks"][0]["inputs"]["relation"].update(version="999"),{"refused"})
mutate("W09",lambda x:x.update(format_version=999),{"refused"})
# A changed source has a new artifact revision and creates a new coherent record.
shutil.move(out/"artifact-offline",fixture)
p=fixture/"evidence/tables/t014.md"
p.write_text(p.read_text().replace("2.0","1.0"))
rc,_=cmd("changed-check",["test",str(fixture),"--claim","C014","--records-dir",str(out/"changed-records"),"--format","json"])
new=next((out/"changed-records").glob("*.json"))
new_data=json.loads(new.read_bytes())
rev1=original_check["inputs"]["binding"]["revision"]
rev2=new_data["checks"][0]["inputs"]["binding"]["revision"]
native,_=replay("W10",rec)
add("W10",rc==1 and rev1!=rev2 and native=="matched",original_revision=rev1,changed_revision=rev2,native=native)
# New genuine self-consistent packet, bearing its own canonical name, is not the original.
native,_=replay("W11",new)
external=sha(new.read_bytes())!=pinned
add("W11",native=="matched" and external,native=native,manifest_refused=external)
altered={"record_sha256":sha(new.read_bytes()),"filename":new.name}
write(out/"modified-manifest.json",altered)
add("W12",sha((out/"modified-manifest.json").read_bytes())!=manifest_pin,manifest_refused=True)
write(out/"results.json",results)
print(sum(r["pass"] for r in results),"/",len(results))
sys.exit(0 if all(r["pass"] for r in results) else 1)
