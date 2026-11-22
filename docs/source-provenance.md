# Publication sources and byte identity

The [artifact index](artifact-origins.csv) maps each accompanying paper, LaTeX source, verification script and data file to its DOI, distribution filename, archive member (when applicable), and SHA-256. The standalone publications are the public Zenodo versions. The archive extracts preserve their original line endings so their hashes can be checked across platforms.

Recheck the repository copies with `python -I -B reproduction/check_sources.py`. To compare against Zenodo, download the matching [main](https://zenodo.org/records/24432050/files/SHA256_A.txt?download=1) or [companion](https://zenodo.org/records/24432210/files/SHA256_B.txt?download=1) digest list. For an extracted file, verify the ZIP first and then hash the indicated member. Each public main edition also supplies a member map between historical and distribution hashes. Repository navigation, issue forms and reproduction instructions were written for this GitHub edition.

The main paper is the source of the companion work in the Zenodo metadata. Cite the existing DOI for each paper. Use a Git commit identifier alongside the DOI when reporting an issue against a particular checkout.
