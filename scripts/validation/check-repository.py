#!/usr/bin/env python3
"""Offline static repository validation; no Wazuh/network/firewall execution."""
from pathlib import Path
from urllib.parse import unquote
import hashlib, json, re, subprocess, tempfile, sys
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[2]
issues=[]
files=[p for p in root.rglob("*") if p.is_file()]
links=0
for p in files:
    if p.suffix==".md":
        for ref in re.findall(r"\!?\[[^\]]*\]\(([^)\s]+)\)",p.read_text(encoding="utf-8")):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:",ref) or ref.startswith("#"): continue
            links+=1
            dest=(p.parent/unquote(ref.split("#")[0])).resolve()
            if not dest.is_relative_to(root) or not dest.exists(): issues.append(f"{p.relative_to(root)}: missing link {ref}")
    elif p.suffix==".xml":
        try: ET.parse(p)
        except ET.ParseError as err: issues.append(f"{p.relative_to(root)}: {err}")
    elif p.suffix==".sh":
        if subprocess.run(["bash","-n",str(p)],capture_output=True).returncode: issues.append(f"{p.relative_to(root)}: invalid bash syntax")
    elif p.suffix==".py":
        try: compile(p.read_text(encoding="utf-8"),str(p),"exec")
        except SyntaxError as err: issues.append(str(err))
    elif p.suffix in (".json",".jsonl"):
        try:
            for item in (p.read_text(encoding="utf-8").splitlines() if p.suffix==".jsonl" else [p.read_text(encoding="utf-8")]): json.loads(item)
        except ValueError as err: issues.append(f"{p.relative_to(root)}: {err}")
with tempfile.TemporaryDirectory() as temp:
    out=Path(temp)/"new-demo"
    run=subprocess.run([sys.executable,str(root/"scripts/demo/reconstruct-camera.py"),"--output",str(out)],capture_output=True,text=True)
    if run.returncode: issues.append("Offline demo failed: "+run.stderr)
    else:
        for p in out.iterdir():
            expected=root/"demo/iot-camera"/p.name
            if not expected.exists() or hashlib.sha256(p.read_bytes()).digest()!=hashlib.sha256(expected.read_bytes()).digest(): issues.append(f"Generated demo differs: {p.name}")
        second=subprocess.run([sys.executable,str(root/"scripts/demo/reconstruct-camera.py"),"--output",str(out)],capture_output=True)
        if second.returncode==0: issues.append("Demo accepted existing output.")
print(f"Files: {len(files)}; Markdown local links checked: {links}")
print("Offline demo: executed; deterministic fixture comparison and no-overwrite guard checked.")
if issues:
    for issue in issues: print("FAIL:",issue)
    sys.exit(1)
print("PASS: static syntax, local links, synthetic fixture integrity. No live detection/network testing performed.")

with tempfile.TemporaryDirectory() as temp:
    out=Path(temp)/"policy"
    run=subprocess.run([sys.executable,str(root/"scripts/demo/simulate-response-policy.py"),"--output",str(out)],capture_output=True,text=True)
    if run.returncode or not (out/"results.json").exists():
        raise SystemExit("FAIL: offline policy simulation")
    assert (out/"results.json").read_bytes()==(root/"demo/response-policy/results.json").read_bytes(), "policy fixture mismatch"
    assert subprocess.run([sys.executable,str(root/"scripts/demo/simulate-response-policy.py"),"--output",str(out)],capture_output=True).returncode!=0
    metrics=json.loads((out/"results.json").read_text())
    print(f"Policy model: {metrics['passed']}/{metrics['total']} checks passed; deterministic report verified.")
