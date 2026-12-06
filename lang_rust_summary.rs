// UNTESTED here (no rustc). Build: rustc -O summary.rs && ./summary data_pcsaft_numeric.csv
use std::env;
use std::fs;

fn main() {
    let path = env::args().nth(1).expect("usage: summary <csv>");
    let text = fs::read_to_string(path).expect("read failed");
    let rows: Vec<Vec<&str>> = text.lines().skip(1).filter(|l| !l.is_empty())
        .map(|l| l.split(',').collect()).collect();
    let n = rows.len() as f64;
    let mw: f64 = rows.iter().map(|r| r[0].parse::<f64>().unwrap()).sum();
    let eps: f64 = rows.iter().map(|r| r[3].parse::<f64>().unwrap()).sum();
    let assoc = rows.iter().filter(|r| r[4] == "True").count() as f64;
    println!("n={}", rows.len());
    println!("mean_molarweight={:.3}", mw / n);
    println!("mean_epsilon_k={:.3}", eps / n);
    println!("association_fraction={:.3}", assoc / n);
}
