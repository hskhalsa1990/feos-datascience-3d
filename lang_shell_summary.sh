#!/bin/sh
# Usage: sh summary.sh data_pcsaft_numeric.csv   (TESTED, POSIX sh)
tail -n +2 "$1" | awk -F',' '{ n++; mw+=$1; eps+=$4; if ($5=="True") a++ }
END {
  printf "n=%d\n", n
  printf "mean_molarweight=%.3f\n", mw/n
  printf "mean_epsilon_k=%.3f\n", eps/n
  printf "association_fraction=%.3f\n", a/n
}'
