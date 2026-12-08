# Release 003 Palomar migration: local verification receipt

**State: migrated proof builds, exact statement comparison and permitted-axiom gate
accepted, six direct kernel replays accepted. The full sandboxed Comparator
command is still pending on a compatible host. Not registered or submitted.**

Tested 8 December 2026. Original immutable source:
[`information-composition/research@b2c21fc7802ad4306d9e65ada2e489c0ad202d33`](https://github.com/information-composition/research/tree/b2c21fc7802ad4306d9e65ada2e489c0ad202d33/release-003/formal),
Release 003 [DOI 10.5281/zenodo.24856095](https://doi.org/10.5281/zenodo.24856095).

## Precise scope

Five definition bodies and both entire theorem statements match the original
public formal supplement, independently of the prose manuscript. The two
compared declarations are:

- `CutCube.palomar_cube_energy_le_three`
- `CutCube.palomar_cube_equality`

The first states the sharp sum-of-squares coefficient bound 3 on arbitrary
finite sign cubes; the second classifies equality on the whole finite type
exactly as a switched triangle. The geometric conversion to cut-polytope
inradius, center and closest facets remains in the paper.

The separate Mathlib-only Challenge is 73 physical lines (3026 UTF-8 bytes),
with two deliberate statement-only proof holes. Its five mathematical
definitions are implemented, not placeholders. Solution and its imported
proof modules have no unfinished proofs or additional axioms.

## Port and pins

- Official Linux Lean **4.35.0**, compiler commit
  `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`.
- Official Mathlib tag **v4.35.0**, commit
  `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Nine GitHub dependency entries pinned by complete hashes in
  `lake-manifest.json`.
- Source-only project comprises five Lean modules, 1045 physical lines:
  Challenge 73, CubeInduction 230, PairRestriction 262, ReleaseThree 450,
  Solution 30. Every source module uses the module system. The three
  ported proof files total 942 lines.

Migration changes are limited to:

1. `module`, public imports and exposed public sections to preserve the
   original globally usable mathematical definitions and proofs.
2. Canonical current Mathlib imports for basic real numbers and real square
   roots (old paths are deprecated private-import shims under the module system).
3. Current names for three if/then elimination lemmas, one local
   `Nontrivial` hypothesis binder and one explicit `unfold pairing`
   in a preexisting `convert` proof.

The local source checker reverts precisely these migration changes and compares
the three entire ported source texts against their original SHA-256-pinned
texts. It also independently compares all five mathematical definition bodies
and both theorem types with the original. All checks passed.

## Observed verification

| Check | Result |
|---|---|
| Fresh project build, pinned Mathlib cache retained, no existing project build outputs | PASS, 1555 jobs |
| Original three proof modules and two Solution wrappers, `#print axioms` | PASS, only `propext`, `Classical.choice`, `Quot.sound` |
| Static module headers, source/Challenge size, imports, exact source fidelity and dependency pins | PASS |
| Formalization.yaml structure, upstream v0.4 schema | PASS |
| Official Comparator, fresh Challenge and Solution exports, exact statement/axiom stage | Accepted before invoking kernels |
| Official default Lean kernel, same Solution export | PASS, exit 0 |
| Lean paranoid kernel | PASS, exit 0 |
| con-ron, verified mode | PASS, 12,308 declarations |
| NanoDa, official Comparator's allowed-axiom configuration | PASS, exit 0 |
| Lean4Lean | PASS, 12,305 declarations checked |
| con-leche, verified mode | PASS, 12,308 declarations |
| Official Comparator deliberately changed Challenge bound 3→2 (negative test outside source tree) | Correctly rejected exact statement mismatch |
| Official Comparator deliberately uses hole-containing Challenge as Solution | Correctly rejected `sorryAx` |
| Unmodified full Linux sandboxed Comparator, including its wrapped kernel invocation | **Not completed: host infrastructure blocker** |

The direct official Comparator reached
`Running Lean default kernel on solution`, then its network namespace
failed to open `NETLINK_ROUTE` under the managed host. The bundled
`Lake/CLI/Check.lean` source unconditionally runs exact comparison
(`compareAt`) and allowed-axiom checking (`checkAxioms`) before it invokes a
kernel. Both gates therefore succeeded for these exported files. Negative
controls independently established that the gates are active. The direct
official kernels above consumed the same fresh, trusted Solution export;
none is a mock or replacement implemented by this project.

No sandbox was disabled, no host security setting was changed, and the
successful direct replay is not represented as full Palomar pipeline success.
A clean pinned Linux host supporting bubblewrap's standard namespaces remains
required for the complete official command and registry verdict.

## Export receipt

Fresh official `leanexport` outputs, targeted at the same two theorem names,
three permitted axioms, primitive kernel constants and quotient builtins as
the bundled Comparator. These are regenerated inputs, not files to commit in a
source-only repository.

```
f83863bda3ff0a3b882d7eef357a331da72fd472a0963e23478082d8763b28bc  Challenge.ndjson
4522b25c2cebcb4e66951be89b1ecb1f52cd53026ba3339be738159f2856438e  Solution.ndjson
```

Official toolchain archive
`lean-4.35.0-linux.tar.zst` is 594,481,375 bytes, SHA-256:
```
7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d
```

For source replay, see README. The intended standard test is
`lake comparator --config comparator.json --paranoid`, using the bundled
Comparator as delivered. The two theorem names, exact mathematical
definitions, allowed axioms and original publication scope must not be
weakened to obtain a green result.

The source is published separately under Apache-2.0 with the responsible owner's
authorization. This migration does not modify the immutable original proof,
claim external peer review or create a Palomar entry. The CI workflow records
the independent full Comparator run on a supported Linux runner; see the
Actions tab for its actual status.
