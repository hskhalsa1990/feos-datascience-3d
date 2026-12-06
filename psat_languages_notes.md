# Same model, many languages

Every file computes the **saturation pressure of methane at 150 K** with the Peng–Robinson EOS (fugacity equality, successive substitution, closed-form cubic roots). All implementations print the same line:

```
Psat(CH4, 150 K) = 1.047802 MPa
```

| Language | File | Status |
|---|---|---|
| Python | `psat_pr.py` | tested |
| JavaScript (Node) | `psat_pr.js` | tested |
| TypeScript | `psat_pr.ts` | tested (`tsc` + Node) |
| C | `psat_pr.c` | tested (gcc) |
| C++17 | `psat_pr.cpp` | tested (g++) |
| Java 11+ | `psat_pr.java` | tested (`java Psat.java`) |
| Perl | `psat_pr.pl` | tested |
| Rust | `psat_pr.rs` | **not run** (no compiler in the authoring environment) |
| Go | `psat_pr.go` | **not run** |
| Julia | `psat_pr.jl` | **not run** |
| R | `psat_pr.R` | **not run** |
| Ruby | `psat_pr.rb` | **not run** |
| C# | `psat_pr.cs` | **not run** |

The untested ports are line-by-line translations of the tested ones; if one does not match the number above, please open an issue.

Run everything that is installed: `./run_all.sh`

Want another language (Fortran, MATLAB, Kotlin, Swift, PHP, Lua, …)? Port `psat_pr.py`; keep the output line identical so `run_all.sh` comparisons stay meaningful.
