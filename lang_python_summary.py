# Usage: python3 summary.py data_pcsaft_numeric.csv   (TESTED)
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
n = len(rows)
print(f"n={n}")
print(f"mean_molarweight={sum(float(r['molarweight']) for r in rows)/n:.3f}")
print(f"mean_epsilon_k={sum(float(r['epsilon_k']) for r in rows)/n:.3f}")
print(f"association_fraction={sum(r['has_association']=='True' for r in rows)/n:.3f}")
