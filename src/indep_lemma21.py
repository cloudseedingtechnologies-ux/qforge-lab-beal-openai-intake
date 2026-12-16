#!/usr/bin/env python3
"""Independent replay of Lemma 2.1 (Beal paper, Dec 14 2026 edition).
Written from the lemma statement, not from the authors' C++ code.
S = { b^e : b >= 1, e >= 4, b^e < N };  T = S union { b^3 : b >= 1, b^3 < N }.
For all u <= v in S test w = u+v and w = v-u for membership in T; count hits and
coprime hits (gcd(u,v) = 1). Strict JSON output, integers only.
Usage: indep_lemma21.py N [hits_out.json]
"""
import sys, json, math
from bisect import bisect_left

def ipow_root_ok(n, e):
    r = round(n ** (1.0 / e))
    for c in (r - 1, r, r + 1):
        if c >= 1 and c ** e == n:
            return True
    return False

def build(N):
    S = set()
    e = 4
    while 2 ** e < N:           # exponent e needs base >= 2 only if 2^e < N
        b = 1
        while b ** e < N:
            S.add(b ** e); b += 1
        e += 1
    b = 1
    while b ** e < N:
        b += 1
    cubes = set()
    b = 1
    while b ** 3 < N:
        cubes.add(b ** 3); b += 1
    return sorted(S), sorted(S | cubes)

def main():
    N = int(sys.argv[1])
    Sl, Tl = build(N)
    T = set(Tl)
    n = len(Sl)
    pairs = sum_hits = diff_hits = cop_s = cop_d = 0
    hits = []
    for i in range(n):
        u = Sl[i]
        for j in range(i, n):
            v = Sl[j]
            pairs += 1
            s = u + v
            if s < N and s in T:
                sum_hits += 1
                g = math.gcd(u, v)
                if g == 1: cop_s += 1
                hits.append(["sum", u, v, s, g])
            d = v - u
            if d > 0 and d in T:
                diff_hits += 1
                g = math.gcd(u, v)
                if g == 1: cop_d += 1
                hits.append(["diff", u, v, d, g])
    # sanity: every S element is a perfect e-th power for some e>=4 (independent re-test)
    bad = [x for x in Sl if not any(ipow_root_ok(x, e) for e in range(4, 64))]
    out = {
        "N": N, "S_size": len(Sl), "T_size": len(Tl), "pairs": pairs,
        "sum_hits": sum_hits, "sum_coprime_hits": cop_s,
        "diff_hits": diff_hits, "diff_coprime_hits": cop_d,
        "S_members_failing_power_retest": len(bad),
    }
    print(json.dumps(out, allow_nan=False, sort_keys=True))
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as f:
            json.dump({"summary": out, "hits": hits}, f, allow_nan=False)
    sys.exit(1 if (cop_s or cop_d) else 0)

if __name__ == "__main__":
    main()
