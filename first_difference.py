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
print("\n| input | first differing step, current master run 1 vs 2 | current master run 1 | current master run 2 | first differing step, fix run 1 vs 2 | fix run 1 | fix run 2 |\n|---|---|---|---|---|---|---|")
same = {"master": 0, "fix": 0, "cross": 0}
for c in sorted(os.listdir("converging_runs/current_master")):
    m1, om1 = scf(f"converging_runs/current_master/{c}/run.out")
    m2, om2 = scf(f"converging_runs/current_master_2/{c}/run.out")
    f1, of1 = scf(f"converging_runs/with_fix/{c}/run.out")
    f2, of2 = scf(f"converging_runs/with_fix_2/{c}/run.out")
    d1, d2 = first_diff(m1, m2), first_diff(f1, f2)
    same["master"] += om1 == om2
    same["fix"] += of1 == of2
    same["cross"] += om1 == of1
    print(f"| {c} | {d1 if d1 else 'none (identical)'} | {om1} | {om2} | {d2 if d2 else 'none (identical)'} | {of1} | {of2} |")
print(f"\nSame outcome (status and number of SCF steps): current master run 1 vs 2 in {same['master']} of 16, fix run 1 vs 2 in {same['fix']} of 16, "
      f"current master run 1 vs fix run 1 in {same['cross']} of 16.")
