#!/usr/bin/env python3
import argparse, importlib.util, json, random, sys

def load_fn(path: str, symbol: str):
    spec = importlib.util.spec_from_file_location("mod_" + symbol, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, symbol)

def fuzz(base_fn, cand_fn, num_inputs: int = 100, seed: int = 42) -> dict:
    rng = random.Random(seed)
    cases = [None, 0, -1, 1, 2, 100, -999, "", "a", "hello world", "0", [], [1, 2, 3], {}, {"a": 1}]
    while len(cases) < num_inputs:
        cases.append(rng.choice([rng.randint(-100, 100), "x" * rng.randint(0, 16), [rng.randint(-5, 5) for _ in range(rng.randint(0, 6))]]))
    crashes, diffs = [], []
    for i, x in enumerate(cases):
        try: rb = (True, base_fn(x))
        except Exception as e: rb = (False, type(e).__name__)
        try: rc = (True, cand_fn(x))
        except Exception as e: rc = (False, type(e).__name__)
        if rb[0] and not rc[0]: crashes.append({"idx": i, "input": repr(x)[:60], "error": rc[1]})
        elif rb != rc: diffs.append({"idx": i, "input": repr(x)[:60], "baseline": repr(rb[1])[:60], "candidate": repr(rc[1])[:60]})
    return {"ok": True, "total_inputs": len(cases), "crash_count": len(crashes), "divergence_count": len(diffs), "equivalent": not crashes and not diffs, "crashes": crashes[:10], "divergences": diffs[:10]}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Zero-dependency Python differential equivalence fuzzer")
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--symbol", required=True)
    ap.add_argument("--inputs", type=int, default=100)
    args = ap.parse_args()
    res = fuzz(load_fn(args.baseline, args.symbol), load_fn(args.candidate, args.symbol), num_inputs=args.inputs)
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["equivalent"] else 1)
