"""Seeded synthetic term insurance tasks. Python 3.10+, standard library only."""
import argparse
import json
import math
import random
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

VERSION = "0.1.0"
FIELDS = ("pv_premiums", "pv_claims", "pv_net")
SCALE = 10000

def cases(seed, count):
    if not 1 <= count <= 1000:
        raise ValueError("count must be 1..1000")
    rng = random.Random(seed)
    result = []
    for j in range(count):
        n = rng.choice([1, 6, 12, 24, 60, 120])
        blocks = []
        left = n
        while left:
            months = min(left, rng.choice([6, 12, 24]))
            blocks.append({"months": months, "death_bps": rng.randrange(0, 80),
                           "lapse_bps": rng.randrange(0, 250), "interest_bps": rng.randrange(-10, 81)})
            left -= months
        # Explicit edge cases without changing the number of tasks.
        if j % 5 == 0:
            for block in blocks:
                block["death_bps"] = block["lapse_bps"] = 0
        if j % 5 == 1:
            for block in blocks:
                block["interest_bps"] = 0
        result.append({"id": f"case_{j+1:04}", "premium": rng.randrange(20, 301),
                       "benefit": rng.randrange(10, 201)*1000, "blocks": blocks})
    return {"version": VERSION, "seed": seed, "cases": result}

def forward(case):
    """Exact rational forward projected cashflows."""
    s = v = Fraction(1)
    p = d = Fraction(0)
    for b in case["blocks"]:
        q,l,i = (Fraction(b[k], SCALE) for k in ("death_bps","lapse_bps","interest_bps"))
        for _ in range(b["months"]):
            p += s*v*case["premium"]
            v /= 1+i
            d += s*q*v*case["benefit"]
            s *= (1-q)*(1-l)
    return dict(zip(FIELDS, (p,d,p-d)))

def backward(case):
    """Independent prospective recursion, 60-digit decimal arithmetic."""
    with localcontext() as ctx:
        ctx.prec = 60
        p = d = Decimal(0)
        for b in reversed(case["blocks"]):
            q,l,i = (Decimal(b[k])/SCALE for k in ("death_bps","lapse_bps","interest_bps"))
            for _ in range(b["months"]):
                p = Decimal(case["premium"]) + (1-q)*(1-l)*p/(1+i)
                d = (q*case["benefit"] + (1-q)*(1-l)*d)/(1+i)
        return dict(zip(FIELDS,(p,d,p-d)))

def cents(x):
    # Exact round-half-even for fractional dollars.
    return round(x * 100)

def reference(case):
    a,b = forward(case), backward(case)
    for k in FIELDS:
        with localcontext() as ctx:
            ctx.prec = 60
            exact = Decimal(a[k].numerator)/Decimal(a[k].denominator)
            if abs(exact-b[k]) > Decimal("1e-40"):
                raise ArithmeticError("Independent references disagree")
    return {k:cents(a[k]) for k in FIELDS}

def score(task, response):
    if not isinstance(response, dict):
        raise ValueError("response must be an object")
    checks = {}
    for c in task["cases"]:
        row = response.get(c["id"], {})
        if not isinstance(row, dict):
            row = {}
        ref = forward(c)
        reference(c)  # Cross-check the reference before use.
        for k in FIELDS:
            x = row.get(k)
            checks[c["id"]+"."+k] = (
                type(x) in (int,float) and math.isfinite(x)
                and abs(Fraction(str(x))-ref[k]) <= Fraction(1,200)
            )
    return {"passed":sum(checks.values()),"total":len(checks),
            "complete_cases":sum(all(checks[c["id"]+"."+k] for k in FIELDS) for c in task["cases"]),
            "cases":len(task["cases"]),"checks":checks}

def prompt(task):
    return """Calculate issue-date expected present values for each independent synthetic term policy.
Each policy starts in force. Premium is paid at the beginning of each month if in force.
Death is evaluated before lapse. Death benefit is paid at month end. Lapse is conditional
on surviving death. All rates below are monthly; divide basis points (bps) by 10000.
Interest is effective monthly; discount each month-end using that month's rate.
Blocks are chronological and rates are constant within each block. No expenses, surrender,
maturity benefit, or cashflows after the final month. Use fractional expected policy counts.
Return only a JSON object keyed by case ID with numeric pv_premiums, pv_claims and pv_net
(premiums minus claims), in dollars rounded to nearest cent. Do not round intermediate values.

""" + json.dumps(task, indent=2) + "\n"

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--seed",type=int,required=True); g.add_argument("--count",type=int,default=10)
    g.add_argument("--out",type=Path,required=True)
    r = sub.add_parser("reference"); r.add_argument("task",type=Path)
    s = sub.add_parser("score"); s.add_argument("task",type=Path); s.add_argument("response",type=Path)
    a = parser.parse_args()
    if a.command == "generate":
        task = cases(a.seed,a.count)
        a.out.mkdir(parents=True,exist_ok=False)
        (a.out/"task.json").write_text(json.dumps(task,indent=2)+"\n",encoding="utf-8")
        (a.out/"assignment.md").write_text(prompt(task),encoding="utf-8")
    elif a.command == "reference":
        task = read(a.task)
        print(json.dumps({c["id"]:{k:v/100 for k,v in reference(c).items()} for c in task["cases"]},indent=2))
    else:
        print(json.dumps(score(read(a.task),read(a.response)),indent=2))

if __name__ == "__main__":
    main()
