#!/usr/bin/env bash
# Usage: bash summary.sh data_pcsaft_numeric.csv   (TESTED)
# Bash reads the file and uses awk only for floating-point arithmetic.
file="$1"
read -r header < "$file"
awk -F',' 'NR>1 {
  n++; mw+=$1; eps+=$4; if ($5=="True") a++
}
END {
  printf "n=%d\n", n
  printf "mean_molarweight=%.3f\n", mw/n
  printf "mean_epsilon_k=%.3f\n", eps/n
  printf "association_fraction=%.3f\n", a/n
}' "$file"
