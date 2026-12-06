;; Text form of the module emitted by build_wasm.py (for reading; the .wasm is generated).
(module
  (memory (export "memory") 1)
  (func (export "sum_f64") (param $ptr i32) (param $n i32) (result f64)
    (local $acc f64) (local $i i32)
    (block $done
      (loop $next
        (br_if $done (i32.ge_s (local.get $i) (local.get $n)))
        (local.set $acc
          (f64.add (local.get $acc)
            (f64.load (i32.add (local.get $ptr) (i32.shl (local.get $i) (i32.const 3))))))
        (local.set $i (i32.add (local.get $i) (i32.const 1)))
        (br $next)))
    (local.get $acc)))
