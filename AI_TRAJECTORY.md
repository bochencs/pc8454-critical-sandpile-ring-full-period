# AI Research Trajectory

This repository contains the solution package for OpenPhysics Commons problem **PC-8454** (*Period-$N$ orbits with probability one at the critical density of the deterministic sandpile ring*), produced with assistance from the **GPT-6 series** models under human supervision by Bo Chen (University of Hong Kong).

## Summary of Workflow

1. **Integer-lift wave analysis (`PROOF.md`)**: Formulated the integer lift of parallel chip-firing on the $N$-ring, established the temporal divisibility rule on moving coordinates, and proved that the rescaled centered primitive converges uniformly to a unimodal triangular wave profile, yielding $\mathbb{P}(P_N = N) \to 1$ for unrestricted $N$ including all composite sizes and all transient configurations.
2. **Quantitative dual extension (`DUAL.md`)**: Derived the dual formulation controlling short-period basin sizes quantitatively.
3. **Verification & packaging (`scripts/verify.py`)**: Verified full state-space basin counts ($N = 3, \dots, 10$) and deterministic long transients ($N = 96, \dots, 320$), compiled `paper.pdf` with stripped metadata, and sanitized `trace/session_trace.jsonl` (11 events).
