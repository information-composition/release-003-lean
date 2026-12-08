# Sharp cube coefficient bound (Information Composition 003)

**Source-only verification project; not submitted or registered.** This source tree ports the
original Release 003 Lean proof to a currently supported Palomar toolchain. It
does not replace, edit or revise the public preprint or its immutable 4.28.0
supplement.

Original paper: [The inradius of the cut polytope and its closest facets](https://doi.org/10.5281/zenodo.24856095).
Original formal sources: [public archive at b2c21fc7802ad4306d9e65ada2e489c0ad202d33](https://github.com/information-composition/research/tree/b2c21fc7802ad4306d9e65ada2e489c0ad202d33/release-003/formal).

## What is actually compared?

A symmetric real zero-diagonal matrix of edge coefficients defines a quadratic
on every sign word with constant term one. Let its energy be the sum of the
squares of undirected edge coefficients.

- `CutCube.palomar_cube_energy_le_three`: nonnegativity on every sign word on
  any finite vertex set implies energy at most 3.
- `CutCube.palomar_cube_equality`: for the entire finite cube under the same
  hypotheses, equality holds exactly for a switched triangle, i.e. three
  vertices with edge weights equal to products of vertex signs and all other
  edges zero.

The original proof uses sign-restriction identities, finite-set induction on
the number of vertices, and a sharp row/merge estimate with its equality cases.
The geometric conversion (inradius, center and closest facets) is proved in the
manuscript, not claimed to have been independently formalized in Lean here.

`Challenge.lean` is a small self-contained mathematical statement module
importing only Mathlib. Its two deliberate proof holes are not part of the
solution. `Solution.lean` gives the same statements from the imported proof
development without importing Challenge. The five mathematical definitions
used in the Challenge are copied verbatim from the published proof sources.

## Replay

Use a Linux machine with Git and bubblewrap, and the exact Lean version named in
`lean-toolchain`. Fetch the **pinned** Mathlib cache/manifest, build, and run
Comparator:

```sh
bash scripts/verify-comparator.sh
```

The toolchain's real Comparator, with its standard sandbox and independent
kernels, is the intended statement/proof comparison. The GitHub Actions
workflow uses the pinned Lean toolchain and registers its bundled NanoDa and
con-ron checkers in a temporary config, as in the official Palomar template. See [VERIFICATION.md](VERIFICATION.md) for actual observed results,
including the explicit remaining full-sandbox host blocker.

## Provenance, disclosure and licence

Erald Cala is the manuscript author, research director and responsible maintainer.
The original paper credits autonomous AI researchers with developing and
auditing the proof and its Lean formalization. The migration was done
by a GPT-6.2 Astra agent. No external referee endorsement is asserted, and the
Lean verdict does not itself establish novelty.

The manuscript and LaTeX were published under CC BY 4.0. The original formal
directory had no standalone code-licence file. This separate source repository is published under the [Apache License 2.0](LICENSE)
with the owner's authorization. The original preprint and formal supplement remain
unchanged. Palomar registration is a separate step; see the
[Palomar submission guide](https://palomar-registry.org/how-to-submit) and
[submission form](https://submit.palomar-registry.org/).
