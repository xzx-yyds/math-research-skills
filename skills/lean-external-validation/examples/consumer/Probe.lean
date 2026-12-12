import SingularPerturbation.Framework.OneDim.DriftTransmission

open M7a1D Set

#check @M7a1D.elliptic_1d_drift_transmission_exists_unique
#print M7a1D.DriftTransmissionSolution
#print M7a1D.driftFluxJumpResidual

namespace ExternalFlux
noncomputable section

abbrev leftSide : Domain1D := ⟨0, 1 / 2, by norm_num⟩
abbrev rightSide : Domain1D := ⟨1 / 2, 1, by norm_num⟩
abbrev zeroData : ℝ → ℝ := fun _ => 0

abbrev Sol (u v : ℝ → ℝ) :=
  DriftTransmissionSolution leftSide rightSide 1 1 1 1 1 0 0
    zeroData zeroData zeroData zeroData zeroData zeroData u v

theorem solve :
    ∃ u v : ℝ → ℝ, Nonempty (Sol u v) ∧
      ∀ p q : ℝ → ℝ, Sol p q → EqOn u p leftSide.closed ∧ EqOn v q rightSide.closed := by
  exact elliptic_1d_drift_transmission_exists_unique
    (L := leftSide) (R := rightSide)
    (νL := 1) (νR := 1) (κL := 1) (κR := 1) (jump := 1) (gL := 0) (gR := 0)
    (aL := zeroData) (aR := zeroData) (bL := zeroData) (bR := zeroData)
    (fL := zeroData) (fR := zeroData)
    rfl zero_lt_one zero_lt_one zero_lt_one zero_lt_one
    contDiffOn_const contDiffOn_const continuousOn_const continuousOn_const
    (fun _ _ => le_rfl) (fun _ _ => le_rfl) continuousOn_const continuousOn_const

theorem correct_slopes : driftFluxJumpResidual 1 1 1 (-(1 / 2)) (1 / 2) = 0 := by
  norm_num [driftFluxJumpResidual]

theorem reversed_slopes : driftFluxJumpResidual 1 1 1 (1 / 2) (-(1 / 2)) = -2 := by
  norm_num [driftFluxJumpResidual]

#print Sol
#print solve
#print axioms solve
#print axioms correct_slopes
#print axioms reversed_slopes

end
end ExternalFlux
