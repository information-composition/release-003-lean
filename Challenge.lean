module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# A sharp coefficient bound on nonnegative sign-cube quadratics

Information Composition Release 003, Erald Cala,
*The inradius of the cut polytope and its closest facets*,
DOI 10.5281/zenodo.24856095.

This stand-alone statement surface records the exact algebraic core of the
manuscript, not a separate Lean formalization of geometric inradius or facets.
A symmetric real matrix with zero diagonal describes undirected edge weights.
Nonnegativity of the constant-one quadratic on every sign word forces its
squared edge-coefficient norm to be at most three. At equality on the entire
finite cube, precisely a switched triangle occurs.
-/

noncomputable section
open Finset
open scoped BigOperators

namespace ReleaseThree
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Exactly three selected vertices have edge weights given by products of
unit real signs at their endpoints. Every other edge has weight zero. -/
def IsSwitchedTriangle (c : ι → ι → ℝ) : Prop :=
  ∃ s : Finset ι, s.card = 3 ∧ ∃ σ : ι → ℝ, (∀ i, |σ i| = 1) ∧
    ∀ i j, c i j = if i ∈ s ∧ j ∈ s ∧ i ≠ j then σ i * σ j else 0
end ReleaseThree

namespace CutCube
variable {ι : Type*} [DecidableEq ι]

/-- Half of the ordered double sum, i.e. undirected-edge sum for symmetric
zero-diagonal matrices. -/
noncomputable def edgeSum (s : Finset ι) (f : ι → ι → ℝ) : ℝ :=
  (∑ j ∈ s, ∑ k ∈ s, f j k) / 2

/-- The edge-weighted quadratic expression on a finite vertex set. -/
def Q (s : Finset ι) (c : ι → ι → ℝ) (x : ι → ℝ) : ℝ :=
  edgeSum s fun i j => c i j * x i * x j

/-- Squared edge-coefficient norm: each undirected edge contributes once
for a symmetric zero-diagonal matrix. -/
def V (s : Finset ι) (c : ι → ι → ℝ) : ℝ := edgeSum s fun i j => (c i j)^2

/-- The quadratic plus constant m is nonnegative at every real sign word
on the finite vertex set; every coordinate within s has square one. -/
def Valid (s : Finset ι) (m : ℝ) (c : ι → ι → ℝ) : Prop :=
  ∀ x : ι → ℝ, (∀ i ∈ s, x i ^ 2 = 1) → 0 ≤ m + Q s c x

/-- A constant-one quadratic with symmetric zero diagonal that is nonnegative
on every sign word has total squared undirected edge coefficients at most 3. -/
theorem palomar_cube_energy_le_three (s : Finset ι) (c : ι → ι → ℝ)
    (sy : ∀ i j, c i j = c j i) (hd : ∀ i, c i i = 0)
    (hv : Valid s 1 c) : V s c ≤ 3 := by
  sorry

/-- On the full finite sign cube, the sharp equality case is precisely a
switched triangle; no geometric conclusions are asserted by this Lean theorem. -/
theorem palomar_cube_equality [Fintype ι] (c : ι → ι → ℝ)
    (sy : ∀ i j, c i j = c j i) (hd : ∀ i, c i i = 0)
    (hv : Valid univ 1 c) : V univ c = 3 ↔ ReleaseThree.IsSwitchedTriangle c := by
  sorry

end CutCube
