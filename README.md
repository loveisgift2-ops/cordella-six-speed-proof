# The six-speed denominator conjecture

**Rolling Bear · Independent Researcher**

[Main preprint · DOI 10.5281/zenodo.24432050](https://doi.org/10.5281/zenodo.24432050) · [Companion preprint · DOI 10.5281/zenodo.24432210](https://doi.org/10.5281/zenodo.24432210)

The main preprint presents a computer-assisted proof of Cordella’s Conjecture 6.2. For six distinct positive integer speeds $W$, let $M(W)$ be the maximum, over one common real time $t$ on the unit circle, of the least distance of $wt$ to an integer among the six speeds. **If $M(W)<1/6$, the reduced denominator of $M(W)$ is odd.** For example, one terminal input attains $4/25$ at $t=23/50$. The theorem concerns the denominator 25. Its scope is this six-speed spectrum question within the Lonely Runner problem.

[Read the proof (PDF)](papers/MAIN_PROOF.pdf) · [Precise statement](docs/theorem.md) · [Report a proof gap, counterexample or reproduction failure](https://github.com/loveisgift2-ops/cordella-six-speed-proof/issues/new/choose)

## Read the argument

The large-sum reconstruction uses integer relations and returns to the original six speeds at a common time. A modular classification and exact-arithmetic certificates handle the finite range. The Cross-210 terminal step computes continuous maxima for twelve explicit inputs. Coverage of all inputs rests on additional analytic and finite arguments in the manuscript. The [proof guide](docs/proof-architecture.md) identifies which steps carry those obligations.

| Zenodo edition | What it preserves |
|---|---|
| [BASIC](https://zenodo.org/records/24432050/files/BASIC_ORIGINAL_PUBLIC.zip?download=1) | Original proofs, research lineage and historical records. |
| [PREMIUM](https://zenodo.org/records/24432050/files/PREMIUM_FIRST_QED_PUBLIC.zip?download=1) | First sealed Cross-210 proof text, its later PDF reading copy and the subsequent review manuscript. |
| [ULTIMATE](https://zenodo.org/records/24432050/files/ULTIMATE_VERIFIED_PUBLIC.zip?download=1) | Independent reconstruction, source bindings and exact-arithmetic verification materials. |

## Run a certificate

From the repository root, using Python 3.10 or later:

```sh
python -I -B verification/exact_peaks.py
```

This prints twelve certified maxima and their attaining times. It also checks a covering of the entire time circle for each upper bound. [Commands, expected outputs and full replay instructions](reproduction/README.md) · [Source hashes](docs/artifact-origins.csv)

## Companion paper

[*One Clock, Several Frequencies*](papers/COMPANION_PAPER.pdf) develops arithmetic and Fourier certificates for commensurate frequencies, compares 44 archived statements with prior work and describes a mathematical model for magnetic diagnostic arrays. Its sampling example uses fixed spatial angles. The KSTAR and JET discussion reports no device performance experiment. The [companion Zenodo record](https://doi.org/10.5281/zenodo.24432210) supplies the theorem catalogue, prior-art comparison and technical supplement.

## Review and attribution

The research used AI for exploration, code development, proof reconstruction, computational cross-checks and documentation. The published records report an internal seal and local independent reconstruction. External peer review and Lean kernel verification are outstanding. [Verification scope](docs/verification-status.md) · [Edition guide](docs/edition-guide.md) · [Provenance](docs/source-provenance.md) · [Citation](CITATION.cff) · [License](LICENSE)
