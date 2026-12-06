// Tests the dashboard's pure filter logic (run: node tests/test_js_logic.js)
const fs = require("fs"), path = require("path"), assert = require("assert");
const html = fs.readFileSync(path.join(__dirname, "dashboard.html"), "utf8");
const logic = html.split("\n").filter(l => true).join("\n");
const start = logic.indexOf("function filterRows"), end = logic.indexOf("if (typeof module");
eval(logic.slice(start, end));
const rows = [
  { name: "a", model: "pcsaft", molarweight: 10, epsilon_k: 100, has_association: true },
  { name: "b", model: "pcsaft", molarweight: 50, epsilon_k: 200, has_association: false },
  { name: "c", model: "saftvrmie", molarweight: 30, epsilon_k: 300, has_association: false },
];
const all = { model: "all", assoc: "all", mwMin: 0, mwMax: Infinity };
assert.strictEqual(filterRows(rows, all).length, 3);
assert.strictEqual(filterRows(rows, { ...all, model: "saftvrmie" }).length, 1);
assert.strictEqual(filterRows(rows, { ...all, assoc: "true" }).length, 1);
assert.strictEqual(filterRows(rows, { ...all, mwMin: 20, mwMax: 40 })[0].name, "c");
const s = summarize(rows);
assert.strictEqual(s.n, 3);
assert.ok(Math.abs(s.mw - 30) < 1e-9);
assert.ok(Math.abs(s.assoc - 1 / 3) < 1e-9);
console.log("dashboard logic tests passed");
