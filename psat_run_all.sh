#!/usr/bin/env bash
# Runs every implementation whose toolchain is installed; all should print the same number.
cd "$(dirname "$0")"; t=$(mktemp -d)
run(){ name=$1; shift; if command -v "$1" >/dev/null 2>&1; then printf "%-11s" "$name"; "$@" 2>&1 | tail -1; else printf "%-11s(skipped: %s not found)\n" "$name" "$1"; fi; }
run Python  python3 psat_pr.py
run JavaScript node psat_pr.js
command -v tsc >/dev/null && { tsc --target es2020 --lib es2020,dom --outDir $t psat_pr.ts >/dev/null 2>&1; printf "%-11s" TypeScript; node $t/psat_pr.js; }
command -v gcc >/dev/null && { gcc -O2 psat_pr.c -o $t/c -lm && printf "%-11s" C && $t/c; }
command -v g++ >/dev/null && { g++ -std=c++17 -O2 psat_pr.cpp -o $t/cpp && printf "%-11s" C++ && $t/cpp; }
run Perl    perl psat_pr.pl
command -v java >/dev/null && { printf "%-11s" Java; java psat_pr.java 2>&1 | tail -1; }
command -v rustc >/dev/null && { rustc -O psat_pr.rs -o $t/rs 2>/dev/null && printf "%-11s" Rust && $t/rs; }
run Go      go run psat_pr.go
run Julia   julia psat_pr.jl
run R       Rscript psat_pr.R
run Ruby    ruby psat_pr.rb
command -v dotnet >/dev/null && echo "C#: create a console project and paste psat_pr.cs as Program.cs (dotnet run)"
