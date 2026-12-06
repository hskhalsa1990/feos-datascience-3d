fn psat(t: f64) -> f64 {
    let (r, tc, pc, w) = (8.314_f64, 190.56_f64, 4.599e6_f64, 0.011_f64);
    let b = 0.0778 * r * tc / pc;
    let m = 0.37464 + 1.54226 * w - 0.26992 * w * w;
    let a = 0.45724 * r * r * tc * tc / pc * (1.0 + m * (1.0 - (t / tc).sqrt())).powi(2);
    let s = 2f64.sqrt();
    let mut p = pc * (5.373 * (1.0 + w) * (1.0 - tc / t)).exp();
    for _ in 0..100 {
        let aa = a * p / (r * t).powi(2);
        let bb = b * p / (r * t);
        let (c2, c1, c0) = (bb - 1.0, aa - 3.0 * bb * bb - 2.0 * bb, -(aa * bb - bb * bb - bb.powi(3)));
        let pp = c1 - c2 * c2 / 3.0;
        let q = 2.0 * c2.powi(3) / 27.0 - c2 * c1 / 3.0 + c0;
        let d = q * q / 4.0 + pp.powi(3) / 27.0;
        let (zl, zv) = if d < 0.0 {
            let mm = 2.0 * (-pp / 3.0).sqrt();
            let th = (3.0 * q / (pp * mm)).clamp(-1.0, 1.0).acos() / 3.0;
            let rs: Vec<f64> = (0..3)
                .map(|k| mm * (th - 2.0 * std::f64::consts::PI * k as f64 / 3.0).cos() - c2 / 3.0)
                .filter(|z| *z > bb)
                .collect();
            (rs.iter().cloned().fold(f64::INFINITY, f64::min), rs.iter().cloned().fold(f64::NEG_INFINITY, f64::max))
        } else {
            let z = (-q / 2.0 + d.sqrt()).cbrt() + (-q / 2.0 - d.sqrt()).cbrt() - c2 / 3.0;
            (z, z)
        };
        let f = |z: f64| z - 1.0 - (z - bb).ln() - aa / (2.0 * s * bb) * ((z + (1.0 + s) * bb) / (z + (1.0 - s) * bb)).ln();
        p *= (f(zl) - f(zv)).exp();
    }
    p
}
fn main() {
    println!("Psat(CH4, 150 K) = {:.6} MPa", psat(150.0) / 1e6);
}
