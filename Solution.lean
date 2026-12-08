module

public import CubeInduction

public section

/-! The two compared statements are exactly the audited core results of
Information Composition Release 003. The Challenge is deliberately not imported. -/

noncomputable section
open Finset
open scoped BigOperators
namespace CutCube

variable {ι : Type*} [DecidableEq ι]

theorem palomar_cube_energy_le_three (s : Finset ι) (c : ι → ι → ℝ)
    (sy : ∀ i j, c i j = c j i) (hd : ∀ i, c i i = 0)
    (hv : Valid s 1 c) : V s c ≤ 3 := by
  exact nonnegative_cube_energy_le_three s c sy hd hv

theorem palomar_cube_equality [Fintype ι] (c : ι → ι → ℝ)
    (sy : ∀ i j, c i j = c j i) (hd : ∀ i, c i i = 0)
    (hv : Valid univ 1 c) : V univ c = 3 ↔ ReleaseThree.IsSwitchedTriangle c := by
  exact nonnegative_cube_equality c sy hd hv

end CutCube

#print axioms CutCube.palomar_cube_energy_le_three
#print axioms CutCube.palomar_cube_equality
