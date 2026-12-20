#!/usr/bin/env python3
# analyze_cones.py — FASE 2, reprodução independente ISCAS85
# Não usa código do DSH. Implementado a partir da especificação.
# Parser .bench próprio, cone por nó, suporte <= 16, tabela-verdade
# em máscara numpy (2^suporte bits), liberada antes do próximo cone.
# Monitor afim por coeficientes: f(0) e a_j = f(e_j) XOR f(0).
# Uso: ulimit -v 1048576; python3 analyze_cones.py --circuit c17 \
#        --bench /home/hatch/pizu/bench/c17.bench \
#        --out /home/hatch/pizu/results/c17_cones.jsonl
import argparse, gc, json, os, re, sys
import numpy as np

def parse_bench(path):
    inputs = []
    outputs = []
    gates = []  # list of dicts {out, typ, ins} in bench order
    gate_by_out = {}
    with open(path) as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"INPUT\((\S+)\)", line)
            if m:
                inputs.append(m.group(1)); continue
            m = re.match(r"OUTPUT\((\S+)\)", line)
            if m:
                outputs.append(m.group(1)); continue
            m = re.match(r"(\S+)\s*=\s*(\w+)\((.*)\)", line)
            if not m:
                raise ValueError(f"linha nao reconhecida em {path}: {line!r}")
            out, typ, args = m.group(1), m.group(2).upper(), m.group(3)
            ins = [a.strip() for a in args.split(",") if a.strip()]
            g = {"out": out, "typ": typ, "ins": ins}
            gates.append(g)
            gate_by_out[out] = g
    return inputs, outputs, gates, gate_by_out

def gate_eval(typ, vals):
    # vals: list of numpy bool arrays
    if typ == "AND":
        r = vals[0].copy()
        for v in vals[1:]:
            r &= v
        return r
    if typ == "NAND":
        r = vals[0].copy()
        for v in vals[1:]:
            r &= v
        return ~r
    if typ == "OR":
        r = vals[0].copy()
        for v in vals[1:]:
            r |= v
        return r
    if typ == "NOR":
        r = vals[0].copy()
        for v in vals[1:]:
            r |= v
        return ~r
    if typ == "XOR":
        r = vals[0].copy()
        for v in vals[1:]:
            r ^= v
        return r
    if typ == "XNOR":
        r = vals[0].copy()
        for v in vals[1:]:
            r ^= v
        return ~r
    if typ == "NOT":
        assert len(vals) == 1
        return ~vals[0]
    if typ in ("BUF", "BUFF", "BUFFER"):
        assert len(vals) == 1
        return vals[0].copy()
    raise ValueError(f"tipo de porta desconhecido: {typ}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--circuit", required=True)
    ap.add_argument("--bench", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    inputs, outputs, gates, gate_by_out = parse_bench(args.bench)
    input_order = {name: i for i, name in enumerate(inputs)}
    # suporte bottom-up, em ordem do bench
    support = {}
    for name in inputs:
        support[name] = {name}
    for g in gates:
        s = set()
        for inp in g["ins"]:
            s |= support[inp]
        support[g["out"]] = s
    # resume: nós já registrados
    done = set()
    if os.path.exists(args.out):
        with open(args.out) as f:
            for line in f:
                if line.strip():
                    try:
                        done.add(json.loads(line)["node"])
                    except Exception:
                        pass
    total_gates = len(gates)
    counted = 0
    skipped_gt16 = 0
    affine_count = 0
    with open(args.out, "a") as out:
        for idx, g in enumerate(gates):
            node = g["out"]
            if node in done:
                continue
            sup_set = support[node]
            s = len(sup_set)
            if s > 16:
                skipped_gt16 += 1
                continue
            if s == 0:
                continue
            # suporte ordenado pela ordem INPUT do bench
            sup_list = sorted(sup_set, key=lambda x: input_order[x])
            pos = {name: j for j, name in enumerate(sup_list)}
            # cone: portas no fanin transitivo, em ordem do bench
            cone_nodes = set()
            stack = [node]
            while stack:
                cur = stack.pop()
                if cur in gate_by_out and cur not in cone_nodes:
                    cone_nodes.add(cur)
                    stack.extend(gate_by_out[cur]["ins"])
            cone_gates = [gg for gg in gates if gg["out"] in cone_nodes]
            # tabela-verdade via numpy, um cone por vez
            N = 1 << s
            E = np.arange(N, dtype=np.int64)
            in_arrays = {}
            for j, name in enumerate(sup_list):
                in_arrays[name] = ((E >> j) & 1).astype(bool)
            del E
            values = {}
            for gg in cone_gates:
                vals = []
                for inp in gg["ins"]:
                    if inp in values:
                        vals.append(values[inp])
                    elif inp in in_arrays:
                        vals.append(in_arrays[inp])
                    else:
                        raise ValueError(f"fanin desconhecido {inp} em {args.circuit} {node}")
                values[gg["out"]] = gate_eval(gg["typ"], vals)
            tt = values[node]
            # afim por coeficientes
            f0 = int(tt[0])
            a_mask = 0
            for j in range(s):
                aj = int(tt[1 << j]) ^ f0
                if aj:
                    a_mask |= (1 << j)
            pred = np.full(N, bool(f0), dtype=bool)
            for j in range(s):
                if (a_mask >> j) & 1:
                    pred ^= in_arrays[sup_list[j]]
            diff = tt != pred
            if diff.any():
                first = int(np.argmax(diff))
                affine = False
                steps = first + 1
            else:
                affine = True
                steps = N
            if affine:
                affine_count += 1
            rec = {
                "circuit": args.circuit,
                "node": node,
                "gate_type": g["typ"],
                "support": s,
                "support_list": sup_list,
                "affine": affine,
                "steps_to_rejection": steps,
                "f0": f0,
                "a_mask": a_mask,
                "cone_gates": len(cone_gates),
            }
            out.write(json.dumps(rec) + "\n")
            out.flush()
            counted += 1
            # liberar a tabela antes do próximo cone
            del tt, pred, diff, values, in_arrays
            gc.collect()
            if counted % 200 == 0:
                print(f"{args.circuit}: {counted} cones processados, afins={affine_count}", flush=True)
    summary = {
        "circuit": args.circuit,
        "total_gates": total_gates,
        "inputs": len(inputs),
        "outputs": len(outputs),
        "counted_support_le16_this_run": counted,
        "skipped_gt16_this_run": skipped_gt16,
        "affine_this_run": affine_count,
    }
    with open(args.out + ".summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary), flush=True)

if __name__ == "__main__":
    main()
