# UNTESTED here (no Julia). Usage: julia summary.jl data_pcsaft_numeric.csv
rows = [split(l, ',') for l in readlines(ARGS[1])[2:end] if !isempty(strip(l))]
n = length(rows)
mw = sum(parse(Float64, r[1]) for r in rows) / n
eps = sum(parse(Float64, r[4]) for r in rows) / n
assoc = count(r -> strip(r[5]) == "True", rows) / n
println("n=$n")
println("mean_molarweight=", round(mw, digits=3))
println("mean_epsilon_k=", round(eps, digits=3))
println("association_fraction=", round(assoc, digits=3))
