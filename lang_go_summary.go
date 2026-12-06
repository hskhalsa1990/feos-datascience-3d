// UNTESTED here (no Go toolchain). Run: go run summary.go data_pcsaft_numeric.csv
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"strconv"
)

func main() {
	f, _ := os.Open(os.Args[1])
	defer f.Close()
	recs, _ := csv.NewReader(f).ReadAll()
	rows := recs[1:]
	var mw, eps float64
	assoc := 0
	for _, r := range rows {
		a, _ := strconv.ParseFloat(r[0], 64)
		b, _ := strconv.ParseFloat(r[3], 64)
		mw += a; eps += b
		if r[4] == "True" { assoc++ }
	}
	n := float64(len(rows))
	fmt.Printf("n=%d\nmean_molarweight=%.3f\nmean_epsilon_k=%.3f\nassociation_fraction=%.3f\n",
		len(rows), mw/n, eps/n, float64(assoc)/n)
}
