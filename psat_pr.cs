using System;
using System.Linq;
class Psat {
    static double Psat_(double T) {
        double R = 8.314, Tc = 190.56, Pc = 4.599e6, w = 0.011;
        double b = 0.0778 * R * Tc / Pc, m = 0.37464 + 1.54226 * w - 0.26992 * w * w;
        double a = 0.45724 * R * R * Tc * Tc / Pc * Math.Pow(1 + m * (1 - Math.Sqrt(T / Tc)), 2);
        double s = Math.Sqrt(2), P = Pc * Math.Exp(5.373 * (1 + w) * (1 - Tc / T));
        for (int i = 0; i < 100; i++) {
            double A = a * P / Math.Pow(R * T, 2), B = b * P / (R * T);
            double c2 = B - 1, c1 = A - 3 * B * B - 2 * B, c0 = -(A * B - B * B - B * B * B);
            double p = c1 - c2 * c2 / 3, q = 2 * Math.Pow(c2, 3) / 27 - c2 * c1 / 3 + c0, D = q * q / 4 + Math.Pow(p, 3) / 27, zl, zv;
            if (D < 0) {
                double mm = 2 * Math.Sqrt(-p / 3), t = Math.Acos(Math.Max(-1, Math.Min(1, 3 * q / (p * mm)))) / 3;
                var r = Enumerable.Range(0, 3).Select(k => mm * Math.Cos(t - 2 * Math.PI * k / 3) - c2 / 3).Where(z => z > B).ToArray();
                zl = r.Min(); zv = r.Max();
            } else zl = zv = Math.Cbrt(-q / 2 + Math.Sqrt(D)) + Math.Cbrt(-q / 2 - Math.Sqrt(D)) - c2 / 3;
            Func<double, double> f = Z => Z - 1 - Math.Log(Z - B) - A / (2 * s * B) * Math.Log((Z + (1 + s) * B) / (Z + (1 - s) * B));
            P *= Math.Exp(f(zl) - f(zv));
        }
        return P;
    }
    static void Main() { Console.WriteLine($"Psat(CH4, 150 K) = {Psat_(150) / 1e6:F6} MPa"); }
}
