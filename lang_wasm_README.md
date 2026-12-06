# WebAssembly
`build_wasm.py` writes `summary.wasm` directly as binary (no compiler needed). `host.js` loads it in Node and computes the sums in wasm. `summary.wat` is the readable text form. Tested in Node. Browser use needs the same `.wasm` file with `WebAssembly.instantiate`.
