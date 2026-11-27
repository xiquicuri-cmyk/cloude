import json, subprocess, sys
C = sys.argv[1]
def check(t):
    r = subprocess.run([sys.executable, "-I", C, "--json", "-"], input=t, capture_output=True, text=True)
    return json.loads(r.stdout)["findings"]
def fmt(fs):
    return " | ".join(f'{f["severity"]}:{f["text"]}→{f.get("suggestion") or "-"}' for f in fs) or "—"

FP = [l.strip() for l in open(sys.argv[2]) if l.strip()]
FN = [l.rstrip("\n").split(" || ") for l in open(sys.argv[3]) if l.strip()]
out = {"fp": [], "fn": []}
for t in FP:
    fs = [f for f in check(t) if f["severity"] in ("error", "warn", "fix")]
    out["fp"].append((t, fmt(fs), bool(fs)))
for t, why in FN:
    fs = check(t)
    out["fn"].append((t, why, fmt(fs), bool(fs)))
json.dump(out, open(sys.argv[4], "w"), ensure_ascii=False, indent=1)
print("FP flagged:", sum(x[2] for x in out["fp"]), "/", len(out["fp"]))
print("FN caught:", sum(x[3] for x in out["fn"]), "/", len(out["fn"]))
