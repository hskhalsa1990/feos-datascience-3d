// UNTESTED here (no V compiler). Run: v run summary.v data_pcsaft_numeric.csv
import os

fn main() {
	lines := os.read_lines(os.args[1]) or { panic(err) }
	mut n := 0
	mut mw := 0.0
	mut eps := 0.0
	mut assoc := 0
	for i, line in lines {
		if i == 0 || line.len == 0 {
			continue
		}
		f := line.split(',')
		mw += f[0].f64()
		eps += f[3].f64()
		if f[4] == 'True' {
			assoc++
		}
		n++
	}
	println('n=${n}')
	println('mean_molarweight=${mw / f64(n):.3f}')
	println('mean_epsilon_k=${eps / f64(n):.3f}')
	println('association_fraction=${f64(assoc) / f64(n):.3f}')
}
