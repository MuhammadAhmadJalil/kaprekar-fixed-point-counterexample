# Infinitely many primitive proper Kaprekar fixed points in base 13

An explicit infinite family disproves the uniqueness conjecture following Theorem 14 in Kay and Downes-Ward (2022).

## Source and conjecture

Anthony Kay and Katrina Downes-Ward, *Fixed Points and Cycles of the Kaprekar Transformation: 1. Odd Bases*, Journal of Integer Sequences **25** (2022), Article 22.6.7.

[Original paper (PDF), p. 18](https://cs.uwaterloo.ca/journals/JIS/VOL25/Kay/kay5.pdf#page=18)

Following Theorem 14, the authors conjecture that in every base congruent to 1 modulo 4, the index in equation (17), consisting of one zero and two copies of every nonzero digit, is the unique primitive proper fixed point. We disprove that claim in base 13. Here the Kaprekar index is the vector of digit counts, and a primitive proper index is regular, has exactly one zero, and satisfies the gcd condition in Definition 9.

## Explicit counterexample

Use base 13, with `A`, `B`, `C` denoting 10, 11, 12. The Kaprekar step sorts a number's digits in descending and ascending order, then subtracts the ascending integer from the descending integer, retaining the original digit width.

The following exact subtraction in base 13 gives a fixed point:

```text
  CCBBAA998887766554443322110
- 011223344455667788899AABBCC
  ---------------------------
  CBA9876544320CBA98876543211
```

The operands are the descending and ascending digit permutations of the result itself. Its index, in order from 0 to C, is

$$(1,2,2,2,3,2,2,2,3,2,2,2,2).$$

Every digit occurs, and $k_{12}=2>k_0=1$. It is primitive since $k_0=1$, and proper since

$$\gcd(k_1,\ldots,k_{11},k_{12}-1)=1.$$

This is automatic because $k_{12}-1=1$. The conjectured index instead has $k_4=k_8=2$. The exhibited index has both counts equal to 3, so it is a different primitive proper fixed point in a base satisfying $13\equiv1\pmod4$.

## Infinite family

For every integer $m\ge 2$, let the base-13 digit string be

```text
N(m) = CBA98765 + (4 repeated m times) + 320CBA9
               + (8 repeated m times) + 76543211
```

Here `+` denotes concatenation, not addition. Its length is $23+2m$. Its digit counts are $k_0=1$, $k_4=k_8=m+1$, and $k_i=2$ for all remaining nonzero digits. The same formula at $m=1$ gives the 25-digit fixed point predicted by equation (17); every $m\ge2$ yields a distinct counterexample.

### Proof by column duplication

The subtraction above establishes the base case $m=2$. In its aligned descending and ascending operands there is a column on the left with 8 above 4, whose incoming and outgoing borrows are both zero. Its output digit is 4. The mirror column on the right has 4 above 8, whose incoming and outgoing borrows are both one. Its output digit is 8, since $4-8-1+13=8$.

Duplicate one such left column and its mirror right column. Each inserted column preserves the incoming/outgoing borrow state of the original, so all other result digits remain unchanged. Both operands remain sorted, and both gain exactly one digit 4 and one digit 8. The resulting difference also gains one 4 and one 8, within the corresponding contiguous output blocks. It is therefore precisely $N(m+1)$, and its sorted digit permutations are the new operands. This proves the inductive step. The same two types of columns remain available after each duplication, with their borrow states unchanged.

Thus $N(m)$ is a fixed point for every $m\ge2$. Its zero and largest-digit counts never change, so it remains regular and primitive proper by the same gcd argument. Since the lengths grow strictly with $m$, the family contains infinitely many distinct primitive proper fixed points in base 13. The uniqueness conjecture is false.

## Reproduce the checks

Python 3. No external dependencies.

```sh
python verify.py
python verify.py --max-m 1000
python generate.py 10
```

The verifier checks exact integer subtraction, digit counts, regularity, the primitive proper gcd condition, and distinct lengths. The finite tests support the implementation; the induction above proves the infinite statement.

## Files

- `README.md` — source, counterexample and infinite-family proof.
- `generate.py` — parameterized family generator.
- `verify.py` — exact-arithmetic verification.
- `examples.json` — sample fixed points and their sorted operands.
- `LICENSE` — MIT license.

## Scope

Documented 7 December 2026. No claim of publication priority, minimality, or completeness of the family is made. Theorem 14 for base 5 is unaffected. The separate conjecture on regular cycles is not addressed by this repository.
