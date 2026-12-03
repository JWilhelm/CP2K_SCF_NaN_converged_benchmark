| case | binary, repeat | last SCF step | outcome | final energy [Ha] |
|---|---|---|---|---|
| Co2MnGe | current_master_1 | 103 | prints "SCF run converged in 103 steps" | -3235718.841920990031213 |
| Co2MnGe | current_master_2 | 103 | prints "SCF run converged in 103 steps" | -3188815.179486512672156 |
| Co2MnGe | with_fix_1 | 102 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Co2MnGe | with_fix_2 | 102 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Pd2MnSn | current_master_1 | 61 | prints "SCF run converged in 61 steps" | -9767648.639659633859992 |
| Pd2MnSn | current_master_2 | 61 | prints "SCF run converged in 61 steps" | -9725449.412321526557207 |
| Pd2MnSn | with_fix_1 | 60 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Pd2MnSn | with_fix_2 | 60 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Sr2CuO2Cl2 | current_master_1 | 118 | prints "SCF run converged in 118 steps" | -4483908.974526759237051 |
| Sr2CuO2Cl2 | current_master_2 | 114 | prints "SCF run converged in 114 steps" | -113860572.316554769873619 |
| Sr2CuO2Cl2 | with_fix_1 | 119 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Sr2CuO2Cl2 | with_fix_2 | 112 | stops: The SCF diverged (NaN or Inf), exit 1 | - |

Further case found after the PR table (not in the PR text): one-section run (0208_onesection, 3 Dec 2026), lean TRAH build + piece 4 + piece 5 f2d416f9c0,
same convergence check as the current master, folder Fe2TiSn_trah_build/lean_trah_piece4:

| case | binary | last SCF step | outcome | final energy [Ha] |
|---|---|---|---|---|
| Fe2TiSn | lean TRAH + piece 4 | 120 | prints "SCF run converged in 120 steps" (Broyden diverges at step 117, density NaN), then TRAH aborts in qs_ks_utils.F:1098 on the NaN energy | - |
