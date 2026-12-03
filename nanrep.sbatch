#!/bin/bash
#SBATCH -N 1 --ntasks-per-node=32 --cpus-per-task=4 -t 02:00:00 -o nanrep_%j.out
# The cases where the current master 0fa5e2d5b4 printed "SCF run converged" with NaN in the scan
# (K2OsCl6_FM ALPHA 0.1, Co2MnGe_FM and Pd2MnSn_FM ALPHA 0.05; inputs copied unchanged from 0202_nanfix/scan3/master), each run
# 2x with runtime_master0fa and 2x with runtime_nanfix2, 8 MPI x 4 OMP, 4 at a time, 40 min each, into 0202_nanfix/rep/<case>/<bin>_<repeat>.
R=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/cp2k_magnetic_scf; T=$R/0220_trah; S=$T/0202_nanfix/scan3/master; O=$T/0202_nanfix/rep
module --force purge; module load DefaultModules toolchain/foss/2025b
export OMP_NUM_THREADS=4 OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
run() { # $1 input dir relative to $S, $2 build dir, $3 binary, $4 repeat
  d=$O/$(basename $1)/$3_$4; mkdir -p $d; cd $d; cp $S/$1/run.inp .
  LD_LIBRARY_PATH=$R/$2/runtime_$3:$LD_LIBRARY_PATH CP2K_DATA_DIR=$R/$2/source_$3/data timeout 40m srun --exact --mem-per-cpu=1875M -n 8 -c 4 --cpu-bind=cores $R/$2/runtime_$3/cp2k.psmp -i run.inp -o run.out
  e=$?; echo "$(date +%T) done $(basename $1) $3_$4 exit $e nan=$(grep -acw NaN run.out)"; }
export -f run; export S O R
for c in K2OsCl6_FM_a0.1 heusler/Co2MnGe_FM_a0.05 heusler/Pd2MnSn_FM_a0.05; do for r in 1 2; do
  echo "$c 0000_build_occrank master0fa $r"; echo "$c 0000_build_trah nanfix2 $r"; done; done | xargs -P 4 -L 1 bash -c 'run $0 $1 $2 $3'
echo NANREP_DONE
