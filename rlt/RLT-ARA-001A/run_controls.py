"""Compare frozen expected tags to CLI outputs, preserving stderr and stdout."""
import collections
import json
import os
from pathlib import Path
import subprocess
import sys

root, out, cli = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=False)
results: list[dict] = []
for job in json.loads((root/"expectations.json").read_text()):
    name = job["artifact"]
    # Native command under the inherited offline seccomp guard.
    p = subprocess.run([str(cli),"test",str(root/name),"--format","json","--no-records"],
                       capture_output=True,text=True,timeout=180,check=False)
    (out/f"{name}.stdout.json").write_text(p.stdout)
    (out/f"{name}.stderr.txt").write_text(p.stderr)
    (out/f"{name}.exit").write_text(str(p.returncode)+"\n")
    try: data=json.loads(p.stdout)
    except json.JSONDecodeError: data={}
    claims={c["claim_id"]:c for c in data.get("claims",[])}
    for ex in job["expected"]:
        actual = claims.get(ex["claim"],{})
        tag=actual.get("properties",[{}])[0].get("outcome",{}).get("tag") if actual.get("properties") else None
        if ex["tag"] == "invalid":
            passed=(p.returncode==2 and tag not in ("holds","violated") and (not actual or actual.get("standing")=="undecided"))
        elif job["mutation"] in ("duplicate_yaml","duplicate_claim","invalid_version","traversal"):
            passed=(p.returncode==2 and tag!="holds")
        else:
            passed=(tag==ex["tag"])
        if job["expected_exit"] is not None: passed=passed and p.returncode==job["expected_exit"]
        if job["mutation"]=="undeclared": passed=passed and "C999" in data.get("undeclared",[])
        results.append({**ex,"artifact":name,"actual":tag,"exit":p.returncode,"pass":passed,
                        "standing":actual.get("standing"),"properties":actual.get("properties",[])})
    print(name, p.returncode, sum(x["pass"] for x in results if x["artifact"]==name),
          "/",len(job["expected"]),flush=True)
(out/"results.json").write_text(json.dumps(results,indent=2)+"\n")
summary=collections.defaultdict(collections.Counter)
for x in results:
    group=x["kind"] if x["artifact"].startswith("generated-") else "boundary" if x["id"].startswith("N") else "parser_gate"
    summary[group]["PASS" if x["pass"] else "FAIL"]+=1
(out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,indent=2))
sys.exit(0 if all(x["pass"] for x in results) else 1)
