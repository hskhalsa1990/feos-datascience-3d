"""Emit a WebAssembly module (lang_wasm_summary.wasm) by writing the binary format directly.

Exports:  memory, sum_f64(ptr: i32, n: i32) -> f64   (sums n doubles starting at ptr)
Run:      python3 build_wasm.py && node host.js data_pcsaft_numeric.csv
Text form for reading: see lang_wasm_summary.wat (same module).
"""
from pathlib import Path


def uleb(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def section(sid: int, payload: bytes) -> bytes:
    return bytes([sid]) + uleb(len(payload)) + payload


def name(s: str) -> bytes:
    b = s.encode()
    return uleb(len(b)) + b


def build() -> bytes:
    types = bytes([0x01, 0x60, 0x02, 0x7F, 0x7F, 0x01, 0x7C])          # (i32,i32)->f64
    funcs = bytes([0x01, 0x00])                                         # one func, type 0
    memory = bytes([0x01, 0x00, 0x01])                                  # one memory, 1 page
    exports = bytes([0x02]) + name("memory") + bytes([0x02, 0x00]) \
              + name("sum_f64") + bytes([0x00, 0x00])
    code_body = (
        bytes([0x02, 0x01, 0x7C, 0x01, 0x7F])                           # locals: f64 acc, i32 i
        + bytes([0x44]) + b"\x00" * 8 + bytes([0x21, 0x02])             # acc = 0.0
        + bytes([0x41, 0x00, 0x21, 0x03])                               # i = 0
        + bytes([0x02, 0x40, 0x03, 0x40])                               # block loop
        + bytes([0x20, 0x03, 0x20, 0x01, 0x4E, 0x0D, 0x01])             # if i >= n break
        + bytes([0x20, 0x02, 0x20, 0x00, 0x20, 0x03, 0x41, 0x03, 0x74, 0x6A])  # addr = ptr + i*8
        + bytes([0x2B, 0x03, 0x00, 0xA0, 0x21, 0x02])                   # acc += load(addr)
        + bytes([0x20, 0x03, 0x41, 0x01, 0x6A, 0x21, 0x03])             # i += 1
        + bytes([0x0C, 0x00, 0x0B, 0x0B])                               # continue, end loop, end block
        + bytes([0x20, 0x02, 0x0B])                                     # return acc
    )
    code = bytes([0x01]) + uleb(len(code_body)) + code_body
    return (b"\x00asm\x01\x00\x00\x00"
            + section(1, types) + section(3, funcs) + section(5, memory)
            + section(7, exports) + section(10, code))


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "lang_wasm_summary.wasm"
    out.write_bytes(build())
    print("wrote", out, out.stat().st_size, "bytes")
