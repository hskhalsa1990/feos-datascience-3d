// UNTESTED here (no Swift). Run: swift summary.swift data_pcsaft_numeric.csv
import Foundation

let path = CommandLine.arguments[1]
let text = try! String(contentsOfFile: path, encoding: .utf8)
let rows = text.split(separator: "\n").dropFirst().map { $0.split(separator: ",", omittingEmptySubsequences: false).map(String.init) }
let n = Double(rows.count)
print("n=\(rows.count)")
print(String(format: "mean_molarweight=%.3f", rows.reduce(0) { $0 + Double($1[0])! } / n))
print(String(format: "mean_epsilon_k=%.3f", rows.reduce(0) { $0 + Double($1[3])! } / n))
print(String(format: "association_fraction=%.3f", Double(rows.filter { $0[4] == "True" }.count) / n))
