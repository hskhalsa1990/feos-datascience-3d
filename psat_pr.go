package main

import (
	"fmt"
	"math"
)

func psat(T float64) float64 {
	R, Tc, Pc, w := 8.314, 190.56, 4.599e6, 0.011
	b := 0.0778 * R * Tc / Pc
	m := 0.37464 + 1.54226*w - 0.26992*w*w
	a := 0.45724 * R * R * Tc * Tc / Pc * math.Pow(1+m*(1-math.Sqrt(T/Tc)), 2)
	s := math.Sqrt2
	P := Pc * math.Exp(5.373*(1+w)*(1-Tc/T))
	for i := 0; i < 100; i++ {
		A := a * P / math.Pow(R*T, 2)
		B := b * P / (R * T)
		c2, c1, c0 := B-1, A-3*B*B-2*B, -(A*B - B*B - B*B*B)
		p := c1 - c2*c2/3
		q := 2*math.Pow(c2, 3)/27 - c2*c1/3 + c0
		D := q*q/4 + math.Pow(p, 3)/27
		var zl, zv float64
		if D < 0 {
			mm := 2 * math.Sqrt(-p/3)
			t := math.Acos(math.Max(-1, math.Min(1, 3*q/(p*mm)))) / 3
			zl, zv = math.Inf(1), math.Inf(-1)
			for k := 0; k < 3; k++ {
				z := mm*math.Cos(t-2*math.Pi*float64(k)/3) - c2/3
				if z > B {
					zl, zv = math.Min(zl, z), math.Max(zv, z)
				}
			}
		} else {
			zl = math.Cbrt(-q/2+math.Sqrt(D)) + math.Cbrt(-q/2-math.Sqrt(D)) - c2/3
			zv = zl
		}
		f := func(Z float64) float64 {
			return Z - 1 - math.Log(Z-B) - A/(2*s*B)*math.Log((Z+(1+s)*B)/(Z+(1-s)*B))
		}
		P *= math.Exp(f(zl) - f(zv))
	}
	return P
}

func main() { fmt.Printf("Psat(CH4, 150 K) = %.6f MPa\n", psat(150)/1e6) }
