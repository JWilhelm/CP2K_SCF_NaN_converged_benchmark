"""first_difference.py: first SCF step at which two runs of the same input differ (total energy column of the SCF lines, all printed digits),
and the outcome of each run. Pairs: the current master vs the fix (converging_runs/) and two repeats of the same binary (NaN cases)."""
import os
import re


def scf(path):
    steps, out = [], "no result"
    for line in open(path, errors="replace"):
        w = line.split()
        if len(w) >= 6 and w[0].isdigit() and w[1] in ("Broy./Diag.", "Pulay/Diag.", "P_Mix/Diag.", "Kerker/Diag.", "DIIS/Diag."):
            steps.append(w[-2])
        if "SCF run converged in" in line:
            out = "converged in " + re.search(r"in +(\d+)", line).group(1)
        elif "SCF run NOT converged" in line:
            out = "not converged"
        elif "The SCF diverged" in line:
            out = "stops: NaN"
    return steps, out


def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i + 1
    return None if len(a) == len(b) else min(len(a), len(b)) + 1


print("| input | first differing SCF step | current master | with the fix |\n|---|---|---|---|")
for c in sorted(os.listdir("converging_runs/current_master")):
    a, oa = scf(f"converging_runs/current_master/{c}/run.out")
    b, ob = scf(f"converging_runs/with_fix/{c}/run.out")
    d = first_diff(a, b)
    print(f"| {c} | {d if d else 'none (identical)'} | {oa} | {ob} |")
print("\n| case | binary | first differing SCF step between repeat 1 and 2 | repeat 1 | repeat 2 |\n|---|---|---|---|---|")
for c in ("Co2MnGe", "Pd2MnSn", "Sr2CuO2Cl2"):
    for b in ("current_master", "with_fix"):
        a1, o1 = scf(f"{c}/{b}_1/run.out")
        a2, o2 = scf(f"{c}/{b}_2/run.out")
        print(f"| {c} | {b} | {first_diff(a1, a2)} | {o1} | {o2} |")
