#!/usr/bin/env bash
# Builds and runs every language program whose toolchain is installed (flat layout).
# Expected output for all of them:  n=1883 / 146.692 / 266.317 / 0.565
cd "$(dirname "$0")"; D=data_pcsaft_numeric.csv; T=$(mktemp -d)
run(){ n=$1; shift; echo "== $n"; "$@" 2>&1 | tail -4; }
command -v python3 >/dev/null && run Python python3 lang_python_summary.py $D
command -v node    >/dev/null && run JavaScript node lang_javascript_summary.js $D
command -v gcc     >/dev/null && { gcc -std=c11 -O2 lang_c_summary.c -o $T/c -lm && run C $T/c $D; }
command -v g++     >/dev/null && { g++ -std=c++17 -O2 lang_cpp_summary.cpp -o $T/cpp && run C++ $T/cpp $D; }
command -v perl    >/dev/null && run Perl perl lang_perl_summary.pl $D
command -v bash    >/dev/null && run Bash bash lang_bash_summary.sh $D
command -v sh      >/dev/null && run Shell sh lang_shell_summary.sh $D
command -v node    >/dev/null && run WASM node lang_wasm_host.js $D
