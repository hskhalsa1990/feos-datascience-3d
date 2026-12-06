// Build: tsc summary.ts && node summary.js data_pcsaft_numeric.csv   (TESTED)
declare const require: any;
declare const process: any;
const fs = require("fs");

const lines: string[] = fs.readFileSync(process.argv[2], "utf8").trim().split("\n");
const header: string[] = lines[0].split(",");
const rows: string[][] = lines.slice(1).map((l: string) => l.split(","));
const col = (name: string): number => header.indexOf(name);
const mean = (name: string): number =>
  rows.reduce((s: number, r: string[]) => s + parseFloat(r[col(name)]), 0) / rows.length;
const assoc = rows.filter((r: string[]) => r[col("has_association")] === "True").length;

console.log(`n=${rows.length}`);
console.log(`mean_molarweight=${mean("molarweight").toFixed(3)}`);
console.log(`mean_epsilon_k=${mean("epsilon_k").toFixed(3)}`);
console.log(`association_fraction=${(assoc / rows.length).toFixed(3)}`);
