function psat(T)
    R, Tc, Pc, w = 8.314, 190.56, 4.599e6, 0.011
    b = 0.0778 * R * Tc / Pc; m = 0.37464 + 1.54226w - 0.26992w^2
    a = 0.45724 * R^2 * Tc^2 / Pc * (1 + m * (1 - sqrt(T / Tc)))^2
    s = sqrt(2); P = Pc * exp(5.373 * (1 + w) * (1 - Tc / T))
    for _ in 1:100
        A = a * P / (R * T)^2; B = b * P / (R * T)
        c2 = B - 1; c1 = A - 3B^2 - 2B; c0 = -(A * B - B^2 - B^3)
        p = c1 - c2^2 / 3; q = 2c2^3 / 27 - c2 * c1 / 3 + c0; D = q^2 / 4 + p^3 / 27
        if D < 0
            mm = 2sqrt(-p / 3); t = acos(clamp(3q / (p * mm), -1, 1)) / 3
            r = filter(z -> z > B, [mm * cos(t - 2pi * k / 3) - c2 / 3 for k in 0:2])
            zl, zv = minimum(r), maximum(r)
        else
            zl = zv = cbrt(-q / 2 + sqrt(D)) + cbrt(-q / 2 - sqrt(D)) - c2 / 3
        end
        f(Z) = Z - 1 - log(Z - B) - A / (2s * B) * log((Z + (1 + s) * B) / (Z + (1 - s) * B))
        P *= exp(f(zl) - f(zv))
    end
    P
end
println("Psat(CH4, 150 K) = ", round(psat(150) / 1e6, digits=6), " MPa")
