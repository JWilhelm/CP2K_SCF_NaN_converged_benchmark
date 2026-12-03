| input | first differing SCF step | current master | with the fix |
|---|---|---|---|
| Co2FeAl_FM_a0.5 | 7 | not converged | not converged |
| Co2FeAl_FM_a0.8 | 2 | not converged | converged in 234 |
| Co2FeGa_FM_a0.5 | 9 | converged in 214 | converged in 137 |
| Co2FeGa_FM_a0.8 | 5 | converged in 251 | converged in 137 |
| Co2MnAl_FM_a0.5 | 8 | converged in 42 | converged in 42 |
| Co2MnAl_FM_a0.8 | 6 | converged in 56 | converged in 56 |
| Co2MnGe_FM_a0.5 | 8 | converged in 61 | converged in 60 |
| Co2MnGe_FM_a0.8 | 8 | converged in 52 | converged in 52 |
| Co2MnSn_FM_a0.5 | 6 | converged in 160 | converged in 210 |
| Co2MnSn_FM_a0.8 | 7 | converged in 69 | converged in 66 |
| Co2NbSn_FM_a0.5 | 4 | converged in 22 | converged in 22 |
| Co2NbSn_FM_a0.8 | 4 | converged in 178 | not converged |
| Fe2TiSn_FM_a0.5 | 6 | converged in 17 | converged in 17 |
| Fe2TiSn_FM_a0.8 | 9 | converged in 17 | converged in 17 |
| Ni2MnIn_FM_a0.5 | 10 | converged in 132 | not converged |
| Ni2MnIn_FM_a0.8 | 3 | converged in 94 | converged in 94 |

| case | binary | first differing SCF step between repeat 1 and 2 | repeat 1 | repeat 2 |
|---|---|---|---|---|
| Co2MnGe | current_master | 5 | converged in 103 | converged in 103 |
| Co2MnGe | with_fix | 6 | stops: NaN | stops: NaN |
| Pd2MnSn | current_master | 5 | converged in 61 | converged in 61 |
| Pd2MnSn | with_fix | 5 | stops: NaN | stops: NaN |
| Sr2CuO2Cl2 | current_master | 26 | converged in 118 | converged in 114 |
| Sr2CuO2Cl2 | with_fix | 28 | stops: NaN | stops: NaN |

| input | first differing step, current master run 1 vs 2 | current master run 1 | current master run 2 | first differing step, fix run 1 vs 2 | fix run 1 | fix run 2 |
|---|---|---|---|---|---|---|
| Co2FeAl_FM_a0.5 | 7 | not converged | not converged | 5 | not converged | not converged |
| Co2FeAl_FM_a0.8 | 2 | not converged | not converged | 2 | converged in 234 | not converged |
| Co2FeGa_FM_a0.5 | 5 | converged in 214 | converged in 164 | 11 | converged in 137 | converged in 107 |
| Co2FeGa_FM_a0.8 | 5 | converged in 251 | converged in 64 | 6 | converged in 137 | converged in 94 |
| Co2MnAl_FM_a0.5 | 8 | converged in 42 | converged in 42 | 9 | converged in 42 | converged in 42 |
| Co2MnAl_FM_a0.8 | 6 | converged in 56 | converged in 56 | 6 | converged in 56 | converged in 56 |
| Co2MnGe_FM_a0.5 | 10 | converged in 61 | converged in 61 | 8 | converged in 60 | converged in 61 |
| Co2MnGe_FM_a0.8 | 7 | converged in 52 | converged in 52 | 7 | converged in 52 | converged in 52 |
| Co2MnSn_FM_a0.5 | 5 | converged in 160 | converged in 184 | 5 | converged in 210 | converged in 206 |
| Co2MnSn_FM_a0.8 | 7 | converged in 69 | converged in 69 | 6 | converged in 66 | converged in 69 |
| Co2NbSn_FM_a0.5 | 4 | converged in 22 | converged in 22 | 4 | converged in 22 | converged in 22 |
| Co2NbSn_FM_a0.8 | 4 | converged in 178 | converged in 99 | 6 | not converged | converged in 280 |
| Fe2TiSn_FM_a0.5 | 6 | converged in 17 | converged in 17 | 9 | converged in 17 | converged in 17 |
| Fe2TiSn_FM_a0.8 | 8 | converged in 17 | converged in 17 | 8 | converged in 17 | converged in 17 |
| Ni2MnIn_FM_a0.5 | 9 | converged in 132 | converged in 133 | 9 | not converged | converged in 113 |
| Ni2MnIn_FM_a0.8 | 3 | converged in 94 | converged in 94 | 6 | converged in 94 | converged in 94 |

Same outcome (status and number of SCF steps): current master run 1 vs 2 in 11 of 16, fix run 1 vs 2 in 8 of 16, current master run 1 vs fix run 1 in 8 of 16.
