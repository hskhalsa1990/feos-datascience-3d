# UNTESTED here (no R). Usage: Rscript summary.R data_pcsaft_numeric.csv
d <- read.csv(commandArgs(trailingOnly = TRUE)[1], stringsAsFactors = FALSE)
cat(sprintf("n=%d\n", nrow(d)))
cat(sprintf("mean_molarweight=%.3f\n", mean(d$molarweight)))
cat(sprintf("mean_epsilon_k=%.3f\n", mean(d$epsilon_k)))
cat(sprintf("association_fraction=%.3f\n", mean(d$has_association == "True")))
