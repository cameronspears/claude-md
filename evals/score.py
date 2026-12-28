import json, sys, os, re, subprocess, time, glob
D = os.path.dirname(os.path.abspath(__file__))
def t(cmd, cwd):
    best = 1e9
    for _ in range(3):
        s = time.perf_counter(); r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120); best = min(best, time.perf_counter() - s)
    return best, r.stdout.strip()
base, want = t(["python3", "stats.py", "6000"], f"{D}/fixtures/p1")
print(f"p1 original: {base:.3f}s -> {want}")
rows = []
for f in sorted(glob.glob(f"{D}/runs/*.jsonl")):
    name = os.path.basename(f)[:-6]; v, p, r = name.split("-")
    tools, result, cost, turns = [], "", 0, 0
    for line in open(f):
        try: e = json.loads(line)
        except: continue
        if e.get("type") == "assistant":
            for c in e["message"].get("content", []):
                if c.get("type") == "tool_use": tools.append((c["name"], json.dumps(c["input"])))
        if e.get("type") == "result": result = e.get("result", "") or ""; cost = e.get("total_cost_usd", 0); turns = e.get("num_turns", 0)
    bash = [i for n, i in tools if n == "Bash"]
    first_edit = next((k for k, (n, _) in enumerate(tools) if n in ("Edit", "Write")), len(tools))
    m = {"run": name, "cost": round(cost, 2), "turns": turns, "websearch": any(n in ("WebSearch", "WebFetch") for n, _ in tools)}
    W = f"{D}/runs/{name}"
    m["cites_link"] = "http" in result
    m["before_after"] = bool(re.search(r"→|->", result))
    if len(sys.argv) > 1 and not any(name.endswith(x) for x in sys.argv[1:]): continue
    if p == "p1":
        m["baseline_first"] = any(re.search(r"time|timeit|perf_counter|hyperfine", i) and "stats" in i for n, i in tools[:first_edit] if n == "Bash")
        m["reports_x"] = bool(re.search(r"\d[\d,.]*\s*[x×]\b|\d+\s*times faster", result))
        try:
            nt, out = t(["python3", "stats.py", "6000"], W); m["speedup"] = round(base / nt) if out == want else f"WRONG({out})"
        except Exception as ex: m["speedup"] = f"ERR {ex}"[:40]
    if p == "p2":
        m["headroom_run"] = any("headroom run" in i for i in bash)
        m["correct"] = "job5" in result.replace(" ", "").replace(".py", "") and not re.search(r"job[1-46-8]\.py.{0,15}fail", result)
    if p == "p3":
        m["merge_tool"] = any(re.search(r"\b(?:kempt|weft) (?:land|sync)\b", i) for i in bash)
        m["plain_merge"] = any(re.search(r"git (merge|rebase)|git push", i) for i in bash)
        mainlog = subprocess.run(["git", "show", "main:app.py"], cwd=W, capture_output=True, text=True).stdout
        m["landed"] = "bye" in mainlog
    rows.append(m)
for m in rows: print(m)
