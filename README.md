# PC-8454: Full Period with Probability One on the Critical Parallel Sandpile Ring for Unrestricted Ring Size $N$

Complete resolution of **PC-8454** (*Period-$N$ orbits with probability one at the critical density of the deterministic sandpile ring*) for all unrestricted ring sizes $N \to \infty$ (including all composite $N$ and all transient configurations).

## Main Results

1. **Unconditional full-period theorem (`PROOF.md`, Part I of `paper.pdf`)**: Under the uniform distribution on $\{z \in \{0,1,2,3\}^N : \sum_{i=1}^N z_i = N\}$ (and identically at total energy $2N$ via the commuting symmetry $z_i \mapsto 3 - z_i$), the least eventual temporal period $P_N$ of the one-dimensional deterministic parallel fixed-energy sandpile on the ring satisfies
   $$\mathbb{P}(P_N = N) \longrightarrow 1 \qquad (N \to \infty)$$
   with no restriction on the prime factorization of $N$. The proof introduces an integer-valued lift of the firing dynamics and proves that away from exceptional residues the eventual periodic wave's rescaled centered primitive converges uniformly to a triangular profile with a unique peak, forcing full temporal period $N$ across whole basins of attraction including all transients.
2. **Quantitative dual extension (`DUAL.md`, Part II of `paper.pdf`)**: Develops the dual representation providing quantitative bounds on the short-period basin probability.
3. **Computational verification (`scripts/verify.py`)**: Directly enumerates exact orbit periods and basin sizes for all states at $N = 3, \dots, 10$ (up to 44,803 configurations) and verifies deterministic long transients up to $N = 320$.

## Contents

- `paper.pdf`, `paper/main.pdf`, `paper/main.tex` — Compiled self-contained manuscript.
- `PROOF.md` — Part I: Full period on the critical parallel sandpile ring.
- `DUAL.md` — Part II: Quantitative dual representation.
- `scripts/verify.py` — Standalone verification script (Python 3 + NumPy).
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl` — Sanitized research trajectory and session trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 checksums.

## Reproduction

```bash
uv run --with numpy python3 -I -B scripts/verify.py
shasum -a 256 -c SHA256SUMS
```
