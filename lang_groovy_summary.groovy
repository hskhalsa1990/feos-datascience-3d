// UNTESTED here (no Groovy). Run: groovy summary.groovy data_pcsaft_numeric.csv
def rows = new File(args[0]).readLines().drop(1).findAll { it } .collect { it.split(',') }
def n = rows.size()
println "n=${n}"
println String.format("mean_molarweight=%.3f", rows.sum { it[0] as double } / n)
println String.format("mean_epsilon_k=%.3f", rows.sum { it[3] as double } / n)
println String.format("association_fraction=%.3f", (rows.count { it[4] == 'True' }) / n)
