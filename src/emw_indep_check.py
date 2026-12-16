#!/usr/bin/env python3
"""Independent check of the recorded powerful-pair tables in the Erdos-Mollin-Walsh
supplement (openai/math, Dec 14 2026). Written from the README description of the
table columns, not from the authors' verify scripts. v2: deterministic Miller-Rabin
+ Pollard rho factorisation (v1 used trial division and was too slow on 30+ digit rows).

Step 1 table columns: n, a, b, c, d, prime_in_n_minus_one, hits
  expected: n = a^2 b^3 (b squarefree), n+1 = c^2 d^3 (d squarefree), 4 | n,
  p prime, p | n-1 and p^2 does not divide n-1 (so n-1 is not powerful).
Step 2 table rows: [b, n, y, d, p]
  expected: n odd, n / b^3 a positive square (b squarefree), n+2 = y^2 d^3 (d squarefree),
  p prime, p || n-2 (so n-2 is not powerful).
Does NOT check completeness of the tables.
Usage: emw_indep_check.py COMPUTATIONS_DIR -> strict JSON, exit 0 iff all rows pass."""
import sys, json, os, math, random

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def _rho(n, rng):
    if n % 2 == 0: return 2
    while True:
        c = rng.randrange(1, n); x = rng.randrange(0, n); y = x; d = 1
        while d == 1:
            x = (x*x + c) % n; y = (y*y + c) % n; y = (y*y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n: return d

def factor(n, rng=None):
    rng = rng or random.Random(20261215)
    f = {}
    if n <= 1: return f
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        if is_prime(m): f[m] = f.get(m, 0) + 1; continue
        for p in range(2, 1000):
            if m % p == 0:
                d = p; break
        else:
            d = _rho(m, rng)
        stack.append(d); stack.append(m // d)
    return f

def powerful(m): return m >= 1 and all(e >= 2 for e in factor(m).values())
def squarefree(m): return m >= 1 and all(e == 1 for e in factor(m).values())
def is_square(m):
    if m < 0: return False
    r = math.isqrt(m); return r * r == m

def check_step1(path):
    rows = [l.split() for l in open(path) if l.strip()]
    rows = rows[1:]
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
    out = {"checker": "emw_indep_check.py", "version": 2, "step1": s1, "step2": s2,
           "scope": "recorded rows only; completeness of the enumeration not checked",
           "verdict": "PASS" if ok else "FAIL"}
    print(json.dumps(out, allow_nan=False, sort_keys=True))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
