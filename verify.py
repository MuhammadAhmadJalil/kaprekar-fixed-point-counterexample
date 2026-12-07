"""Verify the family with exact arithmetic and check the supplied examples."""
import argparse
import json
from collections import Counter
from functools import reduce
from math import gcd
from pathlib import Path
from generate import fixed_point

DIGITS = '0123456789ABC'
BASE = 13


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(m, s):
    counts = Counter(s)
    require(set(s) == set(DIGITS), 'Missing or invalid digit')
    require(len(s) == 23 + 2*m and s[0] != '0', 'Wrong digit width')
    require(counts['0'] == 1 and counts['C'] == 2, 'Not primitive regular')
    require(reduce(gcd, [counts[d] for d in DIGITS[1:-1]] + [counts['C']-1]) == 1,
            'Not proper')
    require(all(counts[d] == (m+1 if d in '48' else 2) for d in DIGITS[1:]),
            'Wrong nonzero digit counts')
    asc = ''.join(sorted(s))
    desc = asc[::-1]
    require(int(desc, BASE)-int(asc, BASE) == int(s, BASE), 'Not a fixed point')
    return asc, desc


def main(max_m):
    require(max_m >= 2, 'Use max-m >= 2')
    examples = json.loads(Path(__file__).with_name('examples.json').read_text())
    require(examples['base'] == BASE and BASE % 4 == 1, 'Wrong base')
    for e in examples['examples']:
        m, s = e['m'], e['number']
        require(s == fixed_point(m), 'Example differs from formula')
        asc, desc = check(m, s)
        require(asc == e['ascending'] and desc == e['descending'], 'Wrong operands')
    previous = 0
    for m in range(1, max_m+1):
        s = fixed_point(m)
        check(m, s)
        require(len(s) > previous, 'Lengths not strictly increasing')
        previous = len(s)
    print(f'PASS: m=1 through {max_m}; {max_m-1} distinct counterexamples verified.')
    print(f'All are primitive proper fixed points; lengths 25 through {previous}.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-m', type=int, default=100)
    main(parser.parse_args().max_m)
