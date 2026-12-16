#!/usr/bin/env python3
"""Independent checker for the Lemma 2.1 replay hit list.
Does not import the producer. Regenerates S and T by a different method
(exponent ranges derived from integer bit lengths; membership by integer
k-th root via binary search), re-verifies every recorded hit exactly, checks
that the hit list is duplicate-free and that the summary agrees, and runs a
completeness recount of all (u,v) pairs with binary search on a sorted list.
Usage: check_hits.py hits.json  -> strict JSON verdict, exit 0 iff PASS."""
import sys, json, math
from bisect import bisect_left

def iroot(n, k):
    if n < 1: return 0
    lo, hi = 1, 1 << ((n.bit_length() + k - 1)//k + 1)
    while lo < hi:
        mid = (lo + hi + 1)//2
        if mid ** k <= n: lo = mid
        else: hi = mid - 1
    return lo

def is_pow_ge(n, kmin):
    if n == 1: return True  # 1 = 1^e for every e
    k = kmin
    while (1 << k) <= n:
        r = iroot(n, k)
        if r ** k == n: return True
        k += 1
    return False

def regen(N):
    S = {1}
    e = 4
    while 2 ** e < N:
        bmax = iroot(N - 1, e)
        for b in range(2, bmax + 1):
            S.add(b ** e)
        e += 1
    T = set(S)
    for b in range(1, iroot(N - 1, 3) + 1):
        T.add(b ** 3)
    return S, T

def main():
    def _bad_const(c):
        raise ValueError("non-RFC-8259 constant in JSON: " + c)
    try:
        with open(sys.argv[1]) as fh:
            d = json.load(fh, parse_constant=_bad_const)
    except ValueError as e:
        print(json.dumps({"checker": "check_hits.py", "errors": [str(e)], "verdict": "FAIL"}, allow_nan=False, sort_keys=True))
        sys.exit(1)
    summ, hits = d["summary"], d["hits"]
    N = summ["N"]
    S, T = regen(N)
    errs = []
    if len(S) != summ["S_size"]: errs.append("S_size")
    if len(T) != summ["T_size"]: errs.append("T_size")
    seen = set(); cs = cd = ns = nd = 0
    for kind, u, v, w, g in hits:
        key = (kind, u, v)
        if key in seen: errs.append("dup %r" % (key,))
        seen.add(key)
        if not (u in S and v in S and u <= v): errs.append("bad pair %r" % (key,)); continue
        if kind == "sum" and w != u + v: errs.append("bad sum %r" % (key,))
        if kind == "diff" and w != v - u: errs.append("bad diff %r" % (key,))
        if w <= 0 or w >= N or w not in T: errs.append("w not in T %r" % (key,))
        gg = math.gcd(u, v)
        if gg != g: errs.append("gcd %r" % (key,))
        if kind == "sum":
            ns += 1; cs += (gg == 1)
        else:
            nd += 1; cd += (gg == 1)
    if (ns, nd, cs, cd) != (summ["sum_hits"], summ["diff_hits"], summ["sum_coprime_hits"], summ["diff_coprime_hits"]):
        errs.append("summary/hit-list mismatch")
    # completeness: recount all pairs independently
    Sl = sorted(S); Tl = sorted(T)
    n = len(Sl); pairs = n * (n + 1)//2
    rs = rd = rcs = rcd = 0
    for i in range(n):
        u = Sl[i]
        for j in range(i, n):
            v = Sl[j]
            for w, is_sum in ((u + v, True), (v - u, False)):
                if w <= 0 or w >= N: continue
                k = bisect_left(Tl, w)
                if k < len(Tl) and Tl[k] == w:
                    cop = math.gcd(u, v) == 1
                    if is_sum: rs += 1; rcs += cop
                    else: rd += 1; rcd += cop
    if pairs != summ["pairs"]: errs.append("pairs")
    if (rs, rd, rcs, rcd) != (ns, nd, cs, cd): errs.append("completeness recount differs: %r" % ((rs, rd, rcs, rcd),))
    verdict = {"checker": "check_hits.py", "N": N, "S_size": len(S), "T_size": len(T), "pairs": pairs,
               "recorded_hits": len(hits), "recount_sum_hits": rs, "recount_diff_hits": rd,
               "recount_sum_coprime": rcs, "recount_diff_coprime": rcd,
               "min_gcd_over_hits": min(h[4] for h in hits) if hits else None,
               "errors": errs, "verdict": "PASS" if not errs else "FAIL"}
    print(json.dumps(verdict, allow_nan=False, sort_keys=True))
    sys.exit(0 if not errs else 1)

if __name__ == "__main__":
    main()
