"""Validate all six lower certificates using direct gcd tests, independent of CRT reconstruction."""
from pathlib import Path
from math import gcd, prod, isqrt
import json
ROOT = Path(__file__).resolve().parents[1]
CASES = {100: (541,2058),150:(863,3576),200:(1223,5318),500:(3571,17326),1000:(7919,41004),1229:(9973,52058)}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def check(obj, k, pmax, gap):
    require(type(obj["k"]) is int and obj["k"] == k, "wrong k")
    require(type(obj["gap"]) is int and obj["gap"] == gap and type(obj["covered"]) is int and obj["covered"] == gap-1, "wrong gap")
    require(type(obj["last_prime"]) is int and obj["last_prime"] == pmax, "wrong last prime")
    primes = [n for n in range(2,pmax+1) if all(n%d for d in range(2,isqrt(n)+1))]
    require(len(primes)==k and primes[-1]==pmax, "prime scope")
    residues = obj["residues"]
    require(isinstance(residues, list) and len(residues)==k and all(type(r) is int and 0<=r<p for p,r in zip(primes,residues)), "residue scope")
    P = prod(primes)
    decimal = obj["left"]
    require(isinstance(decimal, str) and decimal.isascii() and decimal.isdecimal()
            and 1 <= len(decimal) <= 4300 and not decimal.startswith("0"), "invalid left endpoint")
    # Parse in chunks to work with custom Python decimal string limits.
    a = 0
    for i in range(0, len(decimal), 100):
        block = decimal[i:i+100]
        a = a * 10**len(block) + int(block)
    require(0<a<a+gap<P, "outside period")
    require(all((a+r)%p==0 for p,r in zip(primes,residues)), "residue mismatch")
    require(gcd(a,P)==1 and gcd(a+gap,P)==1, "endpoint not coprime")
    for x in range(a+1,a+gap):
        require(gcd(x,P)>1, f"uncovered interior at offset {x-a}")
    return primes[-1]

def main():
    for k,(p,d) in CASES.items():
        obj = json.loads((ROOT/"certificates"/"lower"/f"k{k}.json").read_text())
        check(obj,k,p,d)
        print(f"PASS k={k} p={p} h>={d} Y>={d-1}; {d-1} individual gcd tests",flush=True)

if __name__ == "__main__":
    main()
