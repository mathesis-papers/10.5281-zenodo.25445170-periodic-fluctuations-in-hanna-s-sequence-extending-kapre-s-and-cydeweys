# Periodic fluctuations in Hanna’s sequence. Extending Kapre’s and CydeWeys’ proofs of Kotěšovec’s root-limit conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend the proofs by Kapre and CydeWeys (29 November 2026) of Kotěšovec’s conjecture that a(n)^(1/n) tends to 3 (OEIS A092687, comment of 29 June 2015, revision 11, retained in revision 18). After division by 3^n n^(log_4(3)-1), the sequence approaches a positive nonconstant periodic function of log_4 n. We express this function as a Gaussian integral against a measure obtained from binary expansions with digits 0, 1, 2. The row sums have a related periodic factor.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25445171](https://doi.org/10.5281/zenodo.25445171)
- Concept DOI: [https://doi.org/10.5281/zenodo.25445170](https://doi.org/10.5281/zenodo.25445170)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [oeis-a092687-root-limit](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a092687-root-limit?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Periodic fluctuations in Hanna’s sequence. Extending Kapre’s and CydeWeys’ proofs of Kotěšovec’s root-limit conjecture. Mathesis, version 1. https://doi.org/10.5281/zenodo.25445171

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/95d1e66a364e2e6ef9939fa0834f5b240fb009af/D5/S3/Analytic/Asymptotics/HannaA092687.lean#L153) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/95d1e66a364e2e6ef9939fa0834f5b240fb009af/D5/S3/Analytic/Asymptotics/HannaA092687.lean#L153) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/95d1e66a364e2e6ef9939fa0834f5b240fb009af/D5/S3/Analytic/Asymptotics/HannaA092687.lean#L153) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/95d1e66a364e2e6ef9939fa0834f5b240fb009af/D5/S3/Analytic/Asymptotics/HannaA092687.lean#L153) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
