// Usage: node host.js data_pcsaft_numeric.csv   (TESTED with Node's built-in WebAssembly)
// Parses the CSV in JavaScript, copies the columns into wasm memory, and sums them in wasm.
const fs = require("fs");
const path = require("path");

async function main() {
  const bytes = fs.readFileSync(path.join(__dirname, "lang_wasm_summary.wasm"));
  const { instance } = await WebAssembly.instantiate(bytes, {});
  const { memory, sum_f64 } = instance.exports;

  const lines = fs.readFileSync(process.argv[2], "utf8").trim().split("\n").slice(1);
  const rows = lines.map(l => l.split(","));
  const n = rows.length;
  const mem = new Float64Array(memory.buffer);
  const mwOff = 0, epsOff = n;                       // column offsets in 8-byte units
  rows.forEach((r, i) => { mem[mwOff + i] = parseFloat(r[0]); mem[epsOff + i] = parseFloat(r[3]); });

  const sumMw = sum_f64(0, n);
  const sumEps = sum_f64(epsOff * 8, n);
  const assoc = rows.filter(r => r[4] === "True").length;
  console.log(`n=${n}`);
  console.log(`mean_molarweight=${(sumMw / n).toFixed(3)}`);
  console.log(`mean_epsilon_k=${(sumEps / n).toFixed(3)}`);
  console.log(`association_fraction=${(assoc / n).toFixed(3)}`);
}
main();
