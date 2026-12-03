# Commit message

```
SCF: abort when the density matrix contains NaN or Inf

The convergence measure in cp_sm_mix is a MAX over the density matrix change, and MAX drops NaN, so a diverged SCF with a NaN density matrix was reported as "SCF run converged". A sum of the absolute changes, which keeps NaN and Inf, is now accumulated next to the maximum, and CP2K aborts with a clear message when this sum is not a normal number.
```

# PR title

SCF: abort when the density matrix contains NaN instead of printing "SCF run converged"

# PR body

## Issue

When a diverging SCF makes the density matrix P NaN, CP2K prints "SCF run converged" and continues with it (energies of -3·10⁶ to -1·10⁸ Ha, exit code 0): the convergence measure in `cp_sm_mix` (`src/qs_scf_methods.F`) is the maximum of |ΔP|, and Fortran `MAX` drops NaN, giving 0.

Co₂MnGe (PBE, k-points, Broyden mixing, `ALPHA 0.05`), last SCF steps, energies in Ha; the current CP2K master is 0fa5e2d5b4:

| step | max \|ΔP\|, the current master | energy, the current master | max \|ΔP\|, PR | energy, PR |
|---|---|---|---|---|
| 101 | 99.21 | -276410 | 98.95 | -273624 |
| 102 | 89.38 | -1065411 | 89.78 | -1054943 |
| 103 | 0.0000E+00 | -3235719 | abort | abort |

The two columns differ already at steps 101-102 because a diverging SCF is not reproducible from run to run.

Three magnetic solids (Sr₂CuO₂Cl₂, default `ALPHA 0.2`; Co₂MnGe and Pd₂MnSn, `ALPHA 0.05`), each run twice: the current master prints "SCF run converged" (above: `*** SCF run converged in 103 steps ***`) with a NaN density in 6 of 6 runs, this PR stops with an error message in 6 of 6. Converging runs are not changed by this PR, which only adds a sum and an abort (evidence: the regtests below); 16 converging inputs are compared run by run in the repository, where long Broyden histories differ from run to run with either binary. Inputs, outputs, scripts, per-case table: https://github.com/JWilhelm/CP2K_SCF_NaN_converged_benchmark

## Changes

One file, +12/-1 lines. `cp_sm_mix`, called by direct, Broyden, Pulay and Kerker mixing, also sums |ΔP| (a sum keeps NaN and Inf) and aborts if `abnormal_value` flags it: "The SCF diverged: the density matrix contains NaN or Inf. Reduce MIXING%ALPHA or change MIXING%METHOD."

```fortran
! before
!$OMP REDUCTION(MAX:delta)
! after
!$OMP REDUCTION(MAX:delta) REDUCTION(+:delta_sum)

! new, in both branches of the loop over the matrix elements (second branch: p_new_block)
delta_sum = delta_sum + ABS(p_delta_block(i, j))

! new, after CALL para_env%max(delta)
! MAX drops NaN, so a diverged density would count as converged; the sum keeps NaN and Inf
CALL para_env%sum(delta_sum)
IF (abnormal_value(delta_sum)) THEN
   CALL cp_abort(__LOCATION__, "The SCF diverged: the density matrix contains NaN or Inf. "// &
                 "Reduce MIXING%ALPHA or change MIXING%METHOD.")
END IF
```

## Tests

Regtests (6743 of the CI's 6979 run in this build): 6742 correct; `QS/regtest-rtbse-gxac/h2_pade_ft` aborts identically with the current master. They ran on the current master 0fa5e2d5b4 plus this change; the PR branch is rebased on 448544f62, with `qs_scf_methods.F` and `mathlib.F` unchanged in between.
