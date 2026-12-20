#!/usr/bin/env python3
# compute_maximals.py — FASE 3, reprodução independente ISCAS85
# Não usa código do DSH. Maximais afins = afim que não é sub-cone
# estrito de outro afim. Conferir âncoras ANTES de reportar.
import json, os, re, sys

CIRCUITS = ["c17","c432","c499","c880","c1355","c1908","c2670","c3540","c5315","c6288","c7552"]
ANCHORS = {"c432": ("<", 50.0), "c6288": ("<", 5.0), "c1908": (">", 40.0)}

def parse_bench(path):
    gates = {}
    order = []
    with open(path) as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"(\S+)\s*=\s*(\w+)\((.*)\)", line)
            if m:
                out, ins = m.group(1), [a.strip() for a in m.group(3).split(",") if a.strip()]
                gates[out] = ins
                order.append(out)
    return gates, order

def cone_nodes(gates, node):
    seen = set()
    stack = [node]
    while stack:
        cur = stack.pop()
        if cur in gates and cur not in seen:
            seen.add(cur)
            stack.extend(gates[cur])
    return seen

def main():
    base = "/home/hatch/pizu/results"
    bench_dir = "/home/hatch/pizu/bench"
    summary = {}
    anchor_ok = True
    for c in CIRCUITS:
        path = os.path.join(base, f"{c}_cones.jsonl")
        recs = [json.loads(l) for l in open(path) if l.strip()]
        total = len(recs)
        aff = [r for r in recs if r["affine"]]
        # cone membership só para afins
        gates, _ = parse_bench(os.path.join(bench_dir, f"{c}.bench"))
        cone_map = {r["node"]: cone_nodes(gates, r["node"]) for r in aff}
        aff_nodes = set(cone_map.keys())
        maximals = []
        for r in aff:
            node = r["node"]
            is_sub = False
            for other, cn in cone_map.items():
                if other != node and node in cn:
                    is_sub = True
                    break
            if not is_sub:
                maximals.append(r)
        max_ge3 = [r for r in maximals if r["support"] >= 3]
        max_ge8 = [r for r in maximals if r["support"] >= 8]
        pct = (len(aff) / total * 100) if total else 0.0
        summary[c] = {
            "total_cones_le16": total,
            "affine": len(aff),
            "affine_pct": round(pct, 2),
            "maximal_affine": len(maximals),
            "maximal_ge3": len(max_ge3),
            "maximal_ge8": len(max_ge8),
            "maximal_ge8_nodes": [(r["node"], r["support"]) for r in max_ge8],
        }
        # escrever maximais
        with open(os.path.join(base, f"{c}_maximals.jsonl"), "w") as f:
            for r in maximals:
                f.write(json.dumps(r) + "\n")
        with open(os.path.join(base, f"{c}_maximals_ge8.jsonl"), "w") as f:
            for r in max_ge8:
                f.write(json.dumps(r) + "\n")
        print(f"{c}: total={total} affine={len(aff)} pct={pct:.2f}% maximal={len(maximals)} ge3={len(max_ge3)} ge8={len(max_ge8)}")
    print("== ANCORAS ==")
    for c, (op, thr) in ANCHORS.items():
        pct = summary[c]["affine_pct"]
        ok = (pct < thr) if op == "<" else (pct > thr)
        print(f"{c}: afins {pct:.2f}% {op} {thr}% -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            anchor_ok = False
    with open(os.path.join(base, "chain_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    if not anchor_ok:
        print("ANCORA VIOLADA — PARAR, nao reportar como resultado.")
        sys.exit(2)
    print("ANCORAS: todas PASS — prosseguir para FASE 4.")

if __name__ == "__main__":
    main()
