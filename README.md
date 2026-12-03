# CP2K: "SCF run converged" printed for a NaN density matrix

Benchmark for the CP2K pull request "SCF: abort when the density matrix contains NaN instead of printing "SCF run converged"".

PR: https://github.com/cp2k/cp2k/pull/6755

## Issue

`cp_sm_mix` in `src/qs_scf_methods.F`, called by direct, Broyden, Pulay and Kerker mixing, measures SCF convergence as the maximum of |ΔP| over all elements of the density matrix P. Fortran `MAX` drops NaN, so once a diverging SCF has made P NaN, the maximum is 0 and CP2K prints "SCF run converged" and goes on with this density. With the CP2K pull request, `cp_sm_mix` also sums |ΔP| (a sum keeps NaN and Inf) and aborts when the sum is NaN or Inf: "The SCF diverged: the density matrix contains NaN or Inf. Reduce MIXING%ALPHA or change MIXING%METHOD." The whole change (one file, +12/-1 lines) is in `nan_converged_fix.diff`.

## Setup

All runs: PBE, GTH pseudopotentials, TZV2P-MOLOPT-PBE-GTH basis sets, cutoff 600 Ry, k-points (Monkhorst-Pack `10x10x10` for Co₂MnGe and Pd₂MnSn, `6x6x3` for Sr₂CuO₂Cl₂), Fermi-Dirac smearing at 1000 K, diagonalisation with Broyden mixing (`BETA 0.5`, `ALPHA_MAG 0.8`, `BETA_MAG 0.0`), `EPS_SCF 1.0E-7`, `MAX_SCF 300`. The NaN cases ran with 8 MPI ranks and 4 OpenMP threads each.

Two binaries are compared: the current CP2K master 0fa5e2d5b4 (folders `current_master`) and the same commit plus the change of the pull request (folders `with_fix`).

`MIXING%ALPHA` of the three NaN cases: 0.05 for Co₂MnGe and Pd₂MnSn, 0.2 (the CP2K default) for Sr₂CuO₂Cl₂. Each case ran twice with each binary.

## Results: three cases with a NaN density matrix

The current master prints "SCF run converged" with a NaN density matrix in 6 of 6 runs and ends with exit code 0; with the fix, CP2K stops with the error message in 6 of 6 runs. Energies are given as printed in the output.

| case | binary, repeat | last SCF step | outcome | final energy [Ha] |
|---|---|---|---|---|
| Co₂MnGe | `current_master_1` | 103 | prints "SCF run converged in 103 steps" | -3235718.841920990031213 |
| Co₂MnGe | `current_master_2` | 103 | prints "SCF run converged in 103 steps" | -3188815.179486512672156 |
| Co₂MnGe | `with_fix_1` | 102 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Co₂MnGe | `with_fix_2` | 102 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Pd₂MnSn | `current_master_1` | 61 | prints "SCF run converged in 61 steps" | -9767648.639659633859992 |
| Pd₂MnSn | `current_master_2` | 61 | prints "SCF run converged in 61 steps" | -9725449.412321526557207 |
| Pd₂MnSn | `with_fix_1` | 60 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Pd₂MnSn | `with_fix_2` | 60 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Sr₂CuO₂Cl₂ | `current_master_1` | 118 | prints "SCF run converged in 118 steps" | -4483908.974526759237051 |
| Sr₂CuO₂Cl₂ | `current_master_2` | 114 | prints "SCF run converged in 114 steps" | -113860572.316554769873619 |
| Sr₂CuO₂Cl₂ | `with_fix_1` | 119 | stops: The SCF diverged (NaN or Inf), exit 1 | - |
| Sr₂CuO₂Cl₂ | `with_fix_2` | 112 | stops: The SCF diverged (NaN or Inf), exit 1 | - |

## Results: 16 inputs that do not produce NaN

Eight ferromagnetic Heusler compounds, each with `MIXING%ALPHA` 0.5 and 0.8 (`_a0.5`, `_a0.8` in the input name), ran twice with each binary. The first table compares run 1 of the current master with run 1 of the fix; it gives the first SCF step at which the printed total energies of the two runs differ, and the outcome of each run ("not converged": `EPS_SCF` not reached within `MAX_SCF 300`).

| input | first differing SCF step | the current master | with the fix |
|---|---|---|---|
| `Co2FeAl_FM_a0.5` | 7 | not converged | not converged |
| `Co2FeAl_FM_a0.8` | 2 | not converged | converged in 234 |
| `Co2FeGa_FM_a0.5` | 9 | converged in 214 | converged in 137 |
| `Co2FeGa_FM_a0.8` | 5 | converged in 251 | converged in 137 |
| `Co2MnAl_FM_a0.5` | 8 | converged in 42 | converged in 42 |
| `Co2MnAl_FM_a0.8` | 6 | converged in 56 | converged in 56 |
| `Co2MnGe_FM_a0.5` | 8 | converged in 61 | converged in 60 |
| `Co2MnGe_FM_a0.8` | 8 | converged in 52 | converged in 52 |
| `Co2MnSn_FM_a0.5` | 6 | converged in 160 | converged in 210 |
| `Co2MnSn_FM_a0.8` | 7 | converged in 69 | converged in 66 |
| `Co2NbSn_FM_a0.5` | 4 | converged in 22 | converged in 22 |
| `Co2NbSn_FM_a0.8` | 4 | converged in 178 | not converged |
| `Fe2TiSn_FM_a0.5` | 6 | converged in 17 | converged in 17 |
| `Fe2TiSn_FM_a0.8` | 9 | converged in 17 | converged in 17 |
| `Ni2MnIn_FM_a0.5` | 10 | converged in 132 | not converged |
| `Ni2MnIn_FM_a0.8` | 3 | converged in 94 | converged in 94 |

The change does not alter the mixed density matrix: it only adds a sum and an abort. The differences in this table are run-to-run scatter of long Broyden runs, not an effect of the change: two repeats of the same binary on the same input differ in the same way, from SCF step 5 on for Co₂MnGe and Pd₂MnSn and from step 26 on for Sr₂CuO₂Cl₂ (table below). With either binary, some of the 16 runs therefore need a different number of steps or do not converge within `MAX_SCF`. That converging results do not change is shown by the CP2K regtests (see the pull request).

| case | binary | first differing SCF step between repeat 1 and 2 | repeat 1 | repeat 2 |
|---|---|---|---|---|
| Co₂MnGe | `current_master` | 5 | converged in 103 | converged in 103 |
| Co₂MnGe | `with_fix` | 6 | stops: NaN | stops: NaN |
| Pd₂MnSn | `current_master` | 5 | converged in 61 | converged in 61 |
| Pd₂MnSn | `with_fix` | 5 | stops: NaN | stops: NaN |
| Sr₂CuO₂Cl₂ | `current_master` | 26 | converged in 118 | converged in 114 |
| Sr₂CuO₂Cl₂ | `with_fix` | 28 | stops: NaN | stops: NaN |

In this table "converged in N" for the current master is the "SCF run converged" message printed for the NaN density matrix.

The second run of each of the 16 inputs with each binary shows the same scatter within one binary:

| input | first differing step, current master run 1 vs 2 | current master run 1 | current master run 2 | first differing step, fix run 1 vs 2 | fix run 1 | fix run 2 |
|---|---|---|---|---|---|---|
| `Co2FeAl_FM_a0.5` | 7 | not converged | not converged | 5 | not converged | not converged |
| `Co2FeAl_FM_a0.8` | 2 | not converged | not converged | 2 | converged in 234 | not converged |
| `Co2FeGa_FM_a0.5` | 5 | converged in 214 | converged in 164 | 11 | converged in 137 | converged in 107 |
| `Co2FeGa_FM_a0.8` | 5 | converged in 251 | converged in 64 | 6 | converged in 137 | converged in 94 |
| `Co2MnAl_FM_a0.5` | 8 | converged in 42 | converged in 42 | 9 | converged in 42 | converged in 42 |
| `Co2MnAl_FM_a0.8` | 6 | converged in 56 | converged in 56 | 6 | converged in 56 | converged in 56 |
| `Co2MnGe_FM_a0.5` | 10 | converged in 61 | converged in 61 | 8 | converged in 60 | converged in 61 |
| `Co2MnGe_FM_a0.8` | 7 | converged in 52 | converged in 52 | 7 | converged in 52 | converged in 52 |
| `Co2MnSn_FM_a0.5` | 5 | converged in 160 | converged in 184 | 5 | converged in 210 | converged in 206 |
| `Co2MnSn_FM_a0.8` | 7 | converged in 69 | converged in 69 | 6 | converged in 66 | converged in 69 |
| `Co2NbSn_FM_a0.5` | 4 | converged in 22 | converged in 22 | 4 | converged in 22 | converged in 22 |
| `Co2NbSn_FM_a0.8` | 4 | converged in 178 | converged in 99 | 6 | not converged | converged in 280 |
| `Fe2TiSn_FM_a0.5` | 6 | converged in 17 | converged in 17 | 9 | converged in 17 | converged in 17 |
| `Fe2TiSn_FM_a0.8` | 8 | converged in 17 | converged in 17 | 8 | converged in 17 | converged in 17 |
| `Ni2MnIn_FM_a0.5` | 9 | converged in 132 | converged in 133 | 9 | not converged | converged in 113 |
| `Ni2MnIn_FM_a0.8` | 3 | converged in 94 | converged in 94 | 6 | converged in 94 | converged in 94 |

Two runs of the same binary end with the same status (converged or not converged within `MAX_SCF`) in 16 of 16 inputs for the current master and in 13 of 16 for the fix; the same status and the same number of SCF steps in 11 of 16 and 8 of 16. Run 1 of the current master and run 1 of the fix agree in status in 13 of 16 inputs and in status and number of steps in 8 of 16. The step counts of the current master alone scatter as much (`Co2FeGa_FM_a0.8`: 251 and 64 steps; `Co2NbSn_FM_a0.8`: 178 and 99); over both runs, `MAX_SCF` is reached 4 times with the current master and 5 times with the fix.

## Additional case

Fe₂TiSn (`ALPHA 0.2`, k-points `8x8x8`), run with a development build that has the same convergence check as the current master (`Fe2TiSn_trah_build/lean_trah_piece4`): Broyden mixing diverges at SCF step 117, the density matrix becomes NaN, and the output prints "SCF run converged in 120 steps" before a later routine aborts on the NaN energy.

## Folder layout

- `Co2MnGe/`, `Pd2MnSn/`, `Sr2CuO2Cl2/`: the three NaN cases, each with `current_master_1/`, `current_master_2/`, `with_fix_1/`, `with_fix_2/` (binary and repeat), each holding `run.inp` and `run.out`.
- `converging_runs/current_master/<input>/`, `converging_runs/with_fix/<input>/` (run 1) and `converging_runs/current_master_2/<input>/`, `converging_runs/with_fix_2/<input>/` (run 2): the 16 inputs that do not produce NaN, each with `run.inp` and `run.out`.
- `Fe2TiSn_trah_build/lean_trah_piece4/`: the additional case.
- `nan_converged_fix.diff`: the change of the pull request.
- `table.md`: per-run table of the NaN cases. `first_difference.md`: the two tables on the first differing SCF step, written by `first_difference.py`.
- `nanrep.sbatch`, `nansrnodos.sbatch`: Slurm job scripts of the NaN cases. `PR_TEXT.md`: commit message and text of the pull request.

## How to reproduce

Build CP2K at commit 0fa5e2d5b4 once unchanged and once with `git apply nan_converged_fix.diff`, then run each `run.inp` with both binaries. The two `.sbatch` files show the Slurm commands used (8 MPI ranks, 4 OpenMP threads, `srun ... cp2k.psmp -i run.inp -o run.out`); the paths in them are those of the cluster and have to be adapted. `nanrep.sbatch` also lists a K₂OsCl₆ input, which is not part of this repository. `python3 first_difference.py > first_difference.md`, run in the top folder, builds the two tables on the first differing SCF step from the `run.out` files.
