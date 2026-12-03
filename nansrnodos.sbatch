#!/bin/bash
#SBATCH -N 1 --ntasks-per-node=32 --cpus-per-task=4 -t 01:30:00 -o nansrnodos_%j.out
# What does the current CP2K master do after the NaN "SCF run converged" when the input prints no DOS?
# Sr2CuO2Cl2_AFM (0201_piece4/master/solids) with the &DOS print section removed, 2 repeats with runtime_master0fa,
# 2 with runtime_nanfix2 (if built); 8 MPI x 4 OMP, into 0220_trah/0202_nanfix/sr_nodos/<bin>_<repeat>; exit code of cp2k recorded.
R=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/cp2k_magnetic_scf; T=$R/0220_trah; O=$T/0202_nanfix/sr_nodos
module --force purge; module load DefaultModules toolchain/foss/2025b
export OMP_NUM_THREADS=4 OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
run() { # $1 build dir, $2 binary, $3 repeat
  d=$O/$2_$3; mkdir -p $d; cd $d
  awk '/^ *&DOS *$/ {skip=1} !skip {print} skip && /^ *&END DOS *$/ {skip=0}' $T/0201_piece4/master/solids/Sr2CuO2Cl2_AFM/run.inp > run.inp
  grep -q "&DOS" run.inp && { echo "DOS removal failed"; return; }
  LD_LIBRARY_PATH=$R/$1/runtime_$2:$LD_LIBRARY_PATH CP2K_DATA_DIR=$R/$1/source_$2/data timeout 80m srun --exact --mem-per-cpu=1875M -n 8 -c 4 --cpu-bind=cores $R/$1/runtime_$2/cp2k.psmp -i run.inp -o run.out
  e=$?; echo "$(date +%T) done $2_$3 exit $e"; }
for r in 1 2; do run 0000_build_occrank master0fa $r & done
until [ -x $R/0000_build_trah/runtime_nanfix2/cp2k.psmp ] || grep -q "BUILD_FAIL" $R/0000_build_trah/nanbench_35588732.out; do sleep 60; done
for r in 1 2; do [ -x $R/0000_build_trah/runtime_nanfix2/cp2k.psmp ] && run 0000_build_trah nanfix2 $r & done; wait
echo NANSRNODOS_DONE
