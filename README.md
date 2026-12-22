# Large Collatz experiments

A C and GMP implementation that processes 64 accelerated Collatz iterations per block. Both two-million-bit examples reached 1.

| Starting value | Ordinary steps to 1 |
| --- | ---: |
| Seeded random odd integer | 14,454,533 |
| 2^2,000,000 − 1 | 26,888,562 |

![Bit length over ordinary Collatz steps](large.png)

For a step-by-step example, see [the original Python script](collatz.py) and [its plot starting at 7](collatz.png).

## Credits

Thanks to [@imaami](https://github.com/imaami) for starting the discussion and sharing the C/GMP implementation behind the odd-to-odd benchmark. It uses `mpz_scan1` to count trailing zeros and removes them in a single shift after each odd step.

## Comparing the algorithms

Run `python3 benchmark.py` to build two temporary executables from the same input generator and timing code. Both use `-O3 -march=native`. The benchmark removes trajectory output from both loops and adds step counters to the odd-to-odd version. It checks that each run ends at 1 and matches the ordinary and odd step counts from the original CSV runs.

The timer excludes input generation and the final report. The block algorithm can skip intermediate values, while the odd-to-odd algorithm visits every odd value. The comparison measures time to reach 1 with counts. It does not measure throughput for printing a sequence.

## Reproduce the runs

Run from this directory with 64-bit GMP (default prefix /opt/homebrew).

    make
    python3 test.py
    ./collatz random 2000000 > random.csv
    ./collatz ones 2000000 > ones.csv
    nix-shell -p python3 python3Packages.matplotlib --run 'MPLBACKEND=Agg python3 plot.py'
    python3 descent.py

Random uses GMP MT seed 424242 with top and bottom bits set. Timings include CSV generation but exclude input generation. Runs have no iteration cap. The plot samples block ends and then individual steps in the small tail. It can miss intermediate peaks.

## Why the blocks work

Let T halve evens and map odds to (3n+1)/2. Write n = 2^64 q + r with 0 <= r < 2^64.
After i applications the result is 2^(64-i) 3^k q + T^i(r), where k counts odd branches.
For i < 64 the first term is even, so the low part determines the next branch and induction gives the formula. With q positive the result cannot reach 1 before the block ends. Each block costs 64+k ordinary steps. Since T(x)+1 <= 3(x+1)/2, the low trajectory plus one never exceeds 3^64, safely within 128 bits even before halving an odd update.

For n = 2^m - 1, induction gives T^j(n) = 3^j 2^(m-j) - 1 for 0 <= j <= m.
Thus the first m branches are odd and exactly 2m ordinary steps produce 3^m - 1. The preceding ordinary value is twice that.

## Descent certificate

At depth d, a is the smallest positive representative modulo 2^d. Every start a + q 2^d (q >= 0) maps to b + qc after d applications of T. Splitting q into even and odd gives the two children in descent.py. When b < a and c < 2^d, the entire class has descended and all its descendants can be skipped. The script also directly checks every representative through depth 20 to catch false certifications.

This excludes certified classes from containing a least positive counterexample, since a smaller positive value would reach 1 by minimality. The remaining classes include 1 and require further arguments. This is a finite computation, with no claim of novelty or proof of universal convergence.
