#!/usr/bin/env python3
"""Independent check of the recorded powerful-pair tables in the Erdos-Mollin-Walsh
supplement (openai/math, Dec 14 2026). Written from the README description of the
table columns, not from the authors' verify scripts.

Step 1 table columns: n, a, b, c, d, prime_in_n_minus_one, hits
  expected: n = a^2 b^3 (b squarefree), n+1 = c^2 d^3 (d squarefree), 4 | n, n > 1,
  p prime, p | n-1 and p^2 does not divide n-1.
Step 2 table rows: [b, n, y, d, p]
  expected: n odd, n = a^2 b^3 for some a (b squarefree), n+2 = y^2 d^3 (d squarefree),
  p prime, p || n-2.
Powerful(m): every prime exponent >= 2 (checked by trial division).
Does NOT check completeness of the tables (that the enumeration found every pair).
Usage: emw_indep_check.py COMPUTATIONS_DIR -> strict JSON, exit 0 iff all rows pass."""
import sys, json, os

def factor(m):
    f = {}; d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1; m //= d
        d += 1 if d == 2 else 2
    if m > 1: f[m] = f.get(m, 0) + 1
    return f

def is_prime(p): return p >= 2 and len(factor(p)) == 1 and factor(p).get(p) == 1
def powerful(m): return m >= 1 and all(e >= 2 for e in factor(m).values())
def squarefree(m): return all(e == 1 for e in factor(m).values())
def is_square(m):
    r = int(m ** 0.5)
    while r * r > m: r -= 1
    while (r + 1) * (r + 1) <= m: r += 1
    return r * r == m

def check_step1(path):
    rows = [l.split() for l in open(path) if l.strip()]
    hdr = rows[0]; rows = rows[1:]
    bad = []; ns = set()
    for r in rows:
        n, a, b, c, d, p, hits = map(int, r)
        ok = (n == a*a*b**3 and squarefree(b) and n + 1 == c*c*d**3 and squarefree(d)
              and n % 4 == 0 and powerful(n) and powerful(n + 1)
              and is_prime(p) and (n - 1) % p == 0 and (n - 1) % (p*p) != 0 and not powerful(n - 1))
        if not ok: bad.append(r)
        ns.add(n)
    return {"rows": len(rows), "distinct_n": len(ns), "bad_rows": bad}

def check_step2(path):
    rows = json.load(open(path))["pairs"]
    bad = []; ns = set()
    for b, n, y, d, p in rows:
        # n = a^2 b^3 with b the recorded value: n / b^3 must be a positive square
        ok = (n % b**3 == 0 and is_square(n // b**3) and squarefree(b)
              and n + 2 == y*y*d**3 and squarefree(d) and n % 2 == 1
              and powerful(n) and powerful(n + 2)
              and is_prime(p) and (n - 2) % p == 0 and (n - 2) % (p*p) != 0 and not powerful(n - 2))
        if not ok: bad.append([b, n, y, d, p])
        ns.add(n)
    return {"rows": len(rows), "distinct_n": len(ns), "bad_rows": bad}

def main():
    base = sys.argv[1]
    s1 = check_step1(os.path.join(base, "verify", "pairs.tsv"))
    s2 = check_step2(os.path.join(base, "step2", "pairs.json"))
    ok = not s1["bad_rows"] and not s2["bad_rows"]
    out = {"checker": "emw_indep_check.py", "step1": s1, "step2": s2,
           "scope": "recorded rows only; completeness of the enumeration not checked",
           "verdict": "PASS" if ok else "FAIL"}
    print(json.dumps(out, allow_nan=False, sort_keys=True))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
