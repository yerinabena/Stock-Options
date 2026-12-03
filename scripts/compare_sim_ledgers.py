"""Row-by-row comparison: simulation report vs committed engine ledgers.

Usage: python3 scripts/compare_sim_ledgers.py   (from the repo root)
Prints per-tier match counts and lists EVERY row present in one but not the
other, plus a field-level check (bars/span/recovered) on all matched rows.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

import re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from sma_common import STOCKS
from collections import defaultdict

DATE = r"(\w{3} \d{4}-\d{2}-\d{2})"

def parse_engine(path, section_pat, header_pat, row_has_ticker):
    """-> {(ticker, date): row_text}"""
    out = {}
    cur = None
    in_full = False
    for line in open(path):
        m = re.match(section_pat, line)
        if m:
            cur = m.group(1); in_full = False; continue
        if re.search(header_pat, line):
            in_full = ("2018-01-01" in line); continue
        if "SMA episode ledger" in line:
            in_full = False; continue
        if in_full and re.match(r"^\d+ \| ", line):
            cells = [c.strip() for c in line.split("|")]
            d = None
            for cell in cells[1:4]:
                m2 = re.search(DATE, cell)
                if m2:
                    d = m2; break
            if cur and d:
                out[(cur, d.group(1))] = line.strip()
    return out

def parse_sim(path, tier):
    out = {}
    txt = open(path).read()
    for m in re.finditer(rf'## (\w+) — {tier} SMA[^\n]*\n\n[^\n]*\n\n(\|[^\n]*\n\|[-|]+\n((?:\|[^\n]*\n)*)|\*\*[A-Za-z].*)', txt):
        tick = m.group(1)
        body = m.group(3) or ""
        for r in body.strip().split('\n'):
            if r.startswith('| ') and not r.startswith('| #'):
                cells = [c.strip() for c in r.split('|')]
                d = re.search(DATE, cells[2])
                if d:
                    out[(tick, d.group(1))] = r
    return out

engines = {
    "ETF 50m": parse_engine("sma50m_episode_ledger.md", r"^## (\w+) — ", r"50-month SMA episode ledger \(PRIMARY FOCUS\), 2018-01-01 to date", False),
    "ETF 20m": parse_engine("backtest_20sma_etf_results.md", r"^## (\w+) — ", r"20-month SMA episode ledger 2018-01-01 to date", False),
    "Stock 20m": parse_engine("backtest_20sma_results.md", r"^## ([A-Z]+) — ", r"20-month SMA episode ledger 2018-01-01 to date", False),
    "Stock 50m": parse_engine("backtest_20sma_results.md", r"^## ([A-Z]+) — ", r"50-month SMA episode ledger 2018-01-01 to date", False),
    "200w": parse_engine("backtest_200w_results.md", r"^## (\w+) — ", r"200-week SMA episode ledger 2018-01-01 to 2026-11-27", False),
}
sims = {
    "ETF 50m": parse_sim("simulation_gates_2018_to_date.md", "50-month"),
    "ETF 20m": parse_sim("simulation_gates_2018_to_date.md", "20-month"),
    "Stock 20m": parse_sim("simulation_gates_2018_to_date.md", "20-month"),
    "Stock 50m": parse_sim("simulation_gates_2018_to_date.md", "50-month"),
    "200w": parse_sim("simulation_gates_2018_to_date.md", "200-week"),
}
stock_split = lambda d, key: {k: v for k, v in d.items() if k[0] in set(STOCKS)}
etf_split = lambda d: {k: v for k, v in d.items() if k[0] in set("XLP RSP SOXX QQQ ACWI VTI XLK SPYM XLV XLI".split())}
sims["Stock 20m"] = stock_split(sims["Stock 20m"], None)
sims["Stock 50m"] = stock_split(sims["Stock 50m"], None)
sims["ETF 20m"] = etf_split(sims["ETF 20m"])
sims["ETF 50m"] = etf_split(sims["ETF 50m"])

print(f"{'Tier':<10} {'ledger':>7} {'sim':>7} {'matched':>8} {'only-ledger':>12} {'only-sim':>9}")
gap_rows = []
for tier in engines:
    e, s = engines[tier], sims[tier]
    matched = set(e) & set(s)
    only_e, only_s = set(e) - set(s), set(s) - set(e)
    print(f"{tier:<10} {len(e):>7} {len(s):>7} {len(matched):>8} {len(only_e):>12} {len(only_s):>9}")
    for k in sorted(only_e):
        gap_rows.append(("ONLY IN LEDGER", tier, k, e[k]))
    for k in sorted(only_s):
        gap_rows.append(("ONLY IN SIM", tier, k, s[k]))
print()
print("=== GAPS (every row present in one but not the other) ===")
for kind, tier, k, row in gap_rows:
    print(f"[{kind}] {tier} {k[0]} {k[1]}")
    print(f"    {row[:200]}")
if not gap_rows:
    print("(none)")

print()
print("=== FIELD-LEVEL CHECK on matched rows (bars, span, recovered date) ===")
def fields_ledger(row):
    bars = re.search(r"\| (\d+) \|", row)
    span = re.search(r"\| (\d+) days", row)
    rec = re.search(r"recovered|ONGOING", row)
    recd = re.search(r"\| (\w{3} \d{4}-\d{2}-\d{2}) \(recovered", row)
    return (bars.group(1) if bars else None, span.group(1) if span else None, recd.group(1) if recd else ("ONGOING" if rec else None))
def fields_sim(row):
    cells = [c.strip() for c in row.split("|")]
    return (cells[3], cells[4], cells[9] if cells[10] != "**ONGOING**" else "ONGOING")
diffs = 0
for tier in engines:
    e, s = engines[tier], sims[tier]
    for k in sorted(set(e) & set(s)):
        fe, fs = fields_ledger(e[k]), fields_sim(s[k])
        if fe != fs:
            # ledger span text may include 'so far' for ongoing
            fe2 = (fe[0], fe[1].replace(" so far", "") if fe[1] else None, fe[2])
            if fe2 != fs:
                diffs += 1
                print(f"DIFF {tier} {k}: ledger(bars,span,rec)={fe2} sim={fs}")
print(f"field-level diffs among matched rows: {diffs}")
