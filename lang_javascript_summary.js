// Usage: node summary.js data_pcsaft_numeric.csv   (TESTED)
const fs = require("fs");
const [header, ...lines] = fs.readFileSync(process.argv[2], "utf8").trim().split("\n");
const rows = lines.map((l) => l.split(","));
const n = rows.length;
const mean = (i) => rows.reduce((s, r) => s + parseFloat(r[i]), 0) / n;
console.log(`n=${n}`);
console.log(`mean_molarweight=${mean(0).toFixed(3)}`);
console.log(`mean_epsilon_k=${mean(3).toFixed(3)}`);
console.log(`association_fraction=${(rows.filter((r) => r[4] === "True").length / n).toFixed(3)}`);
