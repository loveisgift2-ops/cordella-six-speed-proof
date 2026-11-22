# Reproduce the small published checks

Use CPython 3.10 or later with assertions enabled. All four commands below use only the standard library. Run from the repository root. On Windows, `py -3` may be used in place of `python`.

```sh
python -I -B reproduction/check_sources.py
python -I -B verification/exact_peaks.py
python -I -B verification/companion/check_filter.py
python -I -B verification/companion/check_angular.py
```

| Check | Expected result |
|---|---|
| Source digests | `Verified 12 published artifacts.` |
| Cross-210 terminal values | Twelve output lines giving the tuple, reduced VALUE, attaining time and covering-chain length. For $(1,3,4,5,18,46)$ the line ends in `4/25 23/50 19`. |
| Fourier | A positive and a negative rational certificate. The final line reports `f(1/15)=4/15; f(3/11)=M=2/11; fast core M=43/130`. |
| Angular moments | First harmonic zero. Second harmonic $(-1+2i)/5$. The script checks nonvanishing for orders 2 through 64. The extension to other orders is a paper argument. |

For the twelve maxima, each stored time proves a lower bound. The checker reads an ordered chain of intervals on which at least one runner's distance is at most the claimed value. Coverage from 0 to 1 proves the upper bound on the full circle. The implementation also recomputes the values from candidate times and compares them with the stored certificates.

The three mathematical scripts each finished in under one second on the local Windows CPython 3.12.10 packaging run. A CPU suffices. The quick checks require no external datasets, GPU or network connection. The full finite replay has separate dependencies and a larger workload. Its runtime was not measured for this release.

For that replay use a working copy of the [ULTIMATE edition](../docs/edition-guide.md). Its `SHARED/W/CAX_CANONICAL_ARCHIVE/submission/` directory contains `reproduce.py`, the stage data and the computational appendix (Python 3.10+ and NumPy). The large-sum reconstruction has its own `SHARED/W/PROPOSITION2_INDEPENDENT_SYNTHESIS_20261122/VERIFICATION.md`. Preserve the relative layout when extracting the complete archive.
