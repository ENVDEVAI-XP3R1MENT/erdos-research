"""Verify two published examples for h(100) >= 2070 with the standard library.

Source of the two decimal integers, in page order
Ali Cherif Azi, A gap of 2070 for the 100th primorial - Jacobsthal, Function.
Zenodo v1, 17 December 2026. https://doi.org/10.5281/zenodo.25309609
Jacobsthal-2070.pdf, pages 1 and 2. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
Only the starting integers were extracted, with line breaks preserved below.
The verification code was written separately for XP3R1MENT using OpenAI.
It does not use Azi's software. This script is separate from run_all.py.
"""
from math import gcd, isqrt, prod

STARTS = (
    (
        "42477228182448604814621484514404548338094667040144175569"
        "08955292122903432238097415460698463548182551754343448060"
        "91158275095995826418212869279019141254984070677817528427"
        "140087952130706776574726903482374419870775881036367"
    ),
    (
        "63291009989021164120709137687922557899818330815996089907"
        "86115819259372007805647615817201758062708154855192144140"
        "85809906350760774760000404321211070759450842796229485861"
        "794050092260005474643980240365705032026430530467147"
    ),
)
GAP = 2070


def check(value, modulus):
    if len(value) != 219 or not value.isascii() or not value.isdecimal():
        raise ValueError("Expected a 219-digit decimal integer")
    start = int(value)
    good = [i for i in range(GAP + 1) if gcd(start + i, modulus) == 1]
    if good != [0, GAP]:
        raise ValueError(f"Unexpected coprime offsets {good}")
    return good


def main():
    primes = [n for n in range(2, 542)
              if all(n % d for d in range(2, isqrt(n) + 1))]
    if len(primes) != 100 or primes[-1] != 541:
        raise RuntimeError("Prime enumeration failed")
    modulus = prod(primes)
    if len(STARTS) != 2 or len({int(s) % modulus for s in STARTS}) != 2:
        raise ValueError("Expected two distinct starts modulo the primorial")
    for page, value in enumerate(STARTS, start=1):
        good = check(value, modulus)
        print(f"PASS Azi p. {page} | coprime offsets {good} | {GAP-1} interior positions")
    print(f"Both published witnesses confirm h(100) >= {GAP}.")


if __name__ == "__main__":
    main()
