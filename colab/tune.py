"""Prompt-tuning harness, not part of the scored team. Runs a team file through the kit's own pipeline and grader.
Fake model (perfect or noisy) by default; LIVE=1 calls Ollama directly at localhost:11434 (no Otari, so
not official: official numbers come from make fight). Usage (from the repo root): python colab/tune.py <repo> <team.yml> [noise] [seeds]"""
import difflib, json, random, re, sys, statistics
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(repo))
from fightnight.corrupt import make_golden, corrupt, _VENDORS, read_csv  # noqa: E402
from fightnight.grade import grade  # noqa: E402
from fightnight.otari import ChatResult  # noqa: E402
from fightnight.pipeline import run_team  # noqa: E402
from fightnight.team import load_team  # noqa: E402

team = load_team(repo / sys.argv[2])
NOISE = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
SEEDS = int(sys.argv[4]) if len(sys.argv) > 4 else 30
VENDORS = [v for vs in _VENDORS.values() for v in vs]
CAT_OF = {v: c for c, vs in _VENDORS.items() for v in vs}
MON = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}
rng = random.Random(7)


def fix_vendor(v):
    key = " ".join(str(v).split()).lower()
    for c in VENDORS:
        if c.lower() == key:
            return c
    return difflib.get_close_matches(key, [c.lower() for c in VENDORS], 1, 0.0) and \
        VENDORS[[c.lower() for c in VENDORS].index(difflib.get_close_matches(key, [c.lower() for c in VENDORS], 1, 0.0)[0])]


def num(s):
    t = re.sub(r"(USD|\$|,|\s)", "", str(s))
    try:
        return f"{float(t):.2f}"
    except ValueError:
        return None


def fix_amount(row):
    return num(row.get("amount")) or num(row.get("category")) or row.get("amount", "")


def fix_date(s):
    s = str(s).strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    if m := re.fullmatch(r"(\d{4})\.(\d{2})\.(\d{2})", s):
        return f"{m[1]}-{m[2]}-{m[3]}"
    if m := re.fullmatch(r"(\d{4})(\d{2})(\d{2})", s):
        return f"{m[1]}-{m[2]}-{m[3]}"
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{2,4})", s):
        a, b = int(m[1]), int(m[2])
        mo, d = (b, a) if a > 12 else (a, b)
        return f"2026-{mo:02d}-{d:02d}"
    if m := re.fullmatch(r"(\d{1,2}) ([A-Za-z]{3}) (\d{4})", s):
        return f"2026-{MON[m[2].lower()]:02d}-{int(m[1]):02d}"
    if m := re.fullmatch(r"([A-Za-z]+) (\d{1,2}), (\d{4})", s):
        return f"2026-{MON[m[1][:3].lower()]:02d}-{int(m[2]):02d}"
    return s


def fix_note(s):
    return " ".join(str(s).replace("“", "").replace("”", "").split())


def answer(system, rows):
    head = system.splitlines()[0]
    out = []
    for r in rows:
        if NOISE and rng.random() < NOISE / 2:
            continue  # the model loses a row
        bad = NOISE and rng.random() < NOISE
        if head.startswith("Every row you are given is junk"):
            out.append({"drop": True})
        elif head.startswith("Every row you get here has a vendor"):
            n = sum(1 for x in rows if x["id"] == r["id"])
            out.append({"id": r["id"], "vendor": r["vendor"] if bad else fix_vendor(r["vendor"]), "drop": n > 1})
        elif '"vendor"' in head:
            out.append({"id": r["id"], "vendor": r["vendor"].upper() if bad else fix_vendor(r["vendor"])})
        elif '"amount"' in head:
            out.append({"id": r["id"], "amount": str(r["amount"]) if bad else fix_amount(r)})
        elif '"category"' in head:
            out.append({"id": r["id"], "category": "dining" if bad else CAT_OF.get(r["vendor"], r["category"])})
        elif '"date"' in head:
            out.append({"id": r["id"], "date": "2026-01-01" if bad else fix_date(r["date"])})
        elif '"note"' in head:
            out.append({"id": r["id"], "note": r["note"] if bad else fix_note(r["note"])})
        elif head.startswith("You find repeated"):
            n = sum(1 for x in rows if x["id"] == r["id"])
            out.append({"id": r["id"], "drop": (n > 1) != bool(bad)})
        else:
            raise SystemExit(f"unknown stage prompt: {head}")
    return json.dumps(out)


def fake_chat(model, messages, max_tokens):
    user = messages[1]["content"]
    rows = json.loads(user[len("Rows:\n"):user.index("\n\nReturn")])
    return ChatResult(answer(messages[0]["content"], rows), 0, 0, 0.0, None, provider="ollama")


def live_chat(model, messages, max_tokens):
    """Same body the kit sends through Otari, sent straight to Ollama: for prompt tuning only.
    Official numbers come from `make fight`."""
    import httpx, time
    body = {"model": model.split(":", 1)[1], "messages": messages, "max_tokens": max_tokens, "temperature": 0.1}
    t0 = time.perf_counter()
    r = httpx.post("http://localhost:11434/v1/chat/completions", json=body, timeout=300)
    r.raise_for_status()
    d = r.json()
    u = d.get("usage", {})
    LAST["reply"] = d["choices"][0]["message"]["content"] or ""
    return ChatResult(d["choices"][0]["message"]["content"] or "", u.get("prompt_tokens", 0), u.get("completion_tokens", 0), time.perf_counter() - t0, None, provider="ollama")


import os  # noqa: E402
LIVE = os.environ.get("LIVE") == "1"
DETAIL = os.environ.get("DETAIL", "1" if LIVE else "0") == "1"  # on by default for real-model runs
LAST = {"reply": ""}
chat = live_chat if LIVE else fake_chat


def on_call(c, calls):
    calls.append(c)
    if DETAIL and LIVE and c.unparsed:
        print(f"    {c.stage}: {c.unparsed} of {c.rows_in} rows unusable; reply was {LAST['reply'][:300]!r}")
FIRST = int(os.environ.get("FIRST_SEED", "1"))
sample = read_csv(repo / "data" / "sample.csv")
scores, reqs, secs = [], [], []
agg = {"dup_kept": 0, "junk_kept": 0, "dropped": 0, "broken": 0}
cols, colbroken, stage_stats = {}, {}, {}
for seed in range(FIRST, FIRST + SEEDS):
    golden = make_golden(50, random.Random(seed))
    messy = corrupt(golden, random.Random(seed + 1), "medium")
    calls = []
    cleaned, _ = run_team(team, [dict(r) for r in messy], sample, chat, lambda c: on_call(c, calls))
    g = grade(golden, messy, cleaned)
    scores.append(g.repair_pct)
    reqs.append(len(calls))
    secs.append(sum(c.seconds for c in calls))
    for k in agg:
        agg[k] += getattr(g, k)
    for c, v in g.per_column.items():
        cols.setdefault(c, []).append(v)
    gold = {r["id"]: r for r in golden}
    first = {}
    for r in messy:
        first.setdefault(r["id"], r)
    for r in cleaned:
        gr, mr = gold.get(r.get("id")), first.get(r.get("id"))
        if gr and mr:
            for c in ("date", "vendor", "amount", "category", "note"):
                if mr[c] == gr[c] and str(r.get(c, "")) != gr[c]:
                    colbroken[c] = colbroken.get(c, 0) + 1
    for c in calls:
        s = stage_stats.setdefault(c.stage, [0, 0.0, 0])
        s[0] += 1; s[1] += c.seconds; s[2] += c.unparsed
    if LIVE:
        print(f"  seed {seed}: {g.repair_pct}% ({g.fixed}/{g.problems} fixed, {g.broken} broken, dup {g.dup_kept}, junk {g.junk_kept}) {secs[-1]:.0f}s", flush=True)
    if DETAIL:
        # every cell that came out wrong: column, what the messy file had, what we wrote, what was right
        out_by_id = {}
        for r in cleaned:
            out_by_id.setdefault(str(r.get("id", "")).strip(), []).append(r)
        for r in out_by_id.get("", []):
            print(f"    junk kept: {[r.get(c) for c in ('date', 'vendor', 'amount', 'category', 'note')]}")
        for gid, gr in gold.items():
            got = out_by_id.get(gid, [])
            if len(got) != 1:
                print(f"    {gid}: {len(got)} copies kept" + (f" (categories {[c.get('category') for c in got]})" if got else ""))
                continue
            for c in ("date", "vendor", "amount", "category", "note"):
                if str(got[0].get(c, "")) != gr[c]:
                    print(f"    {c:8} {first[gid][c]!r} -> {got[0].get(c)!r}  want {gr[c]!r}")
print(f"{team.name} {'LIVE' if LIVE else f'noise={NOISE}'} seeds={SEEDS}: net repair mean {statistics.mean(scores):.1f}% min {min(scores)} max {max(scores)}, requests/fight {statistics.mean(reqs):.0f}, seconds/fight {statistics.mean(secs):.0f}")
print("  totals over all seeds:", agg)
print("  per column repair mean:", {c: round(statistics.mean(v), 1) for c, v in cols.items()})
print("  clean cells broken, by column:", colbroken)
print("  per stage [requests, seconds, rows lost]:", {k: [v[0], round(v[1]), v[2]] for k, v in stage_stats.items()})
