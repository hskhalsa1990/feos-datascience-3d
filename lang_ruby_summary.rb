# UNTESTED here (no Ruby). Usage: ruby summary.rb data_pcsaft_numeric.csv
rows = File.readlines(ARGV[0], chomp: true).drop(1).reject(&:empty?).map { |l| l.split(",") }
n = rows.size.to_f
puts "n=#{rows.size}"
puts format("mean_molarweight=%.3f", rows.sum { |r| r[0].to_f } / n)
puts format("mean_epsilon_k=%.3f", rows.sum { |r| r[3].to_f } / n)
puts format("association_fraction=%.3f", rows.count { |r| r[4] == "True" } / n)
