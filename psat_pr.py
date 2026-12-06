import math
R, Tc, Pc, w = 8.314, 190.56, 4.599e6, 0.011
cb = lambda x: math.copysign(abs(x) ** (1 / 3), x)
def psat(T):
    b = .0778 * R * Tc / Pc; m = .37464 + 1.54226 * w - .26992 * w * w
    a = .45724 * R * R * Tc * Tc / Pc * (1 + m * (1 - math.sqrt(T / Tc))) ** 2
    s = math.sqrt(2); P = Pc * math.exp(5.373 * (1 + w) * (1 - Tc / T))
    for _ in range(100):
        A = a * P / (R * T) ** 2; B = b * P / (R * T)
        c2 = B - 1; c1 = A - 3 * B * B - 2 * B; c0 = -(A * B - B * B - B ** 3)
        p = c1 - c2 * c2 / 3; q = 2 * c2 ** 3 / 27 - c2 * c1 / 3 + c0; D = q * q / 4 + p ** 3 / 27
        if D < 0:
            mm = 2 * math.sqrt(-p / 3); t = math.acos(max(-1, min(1, 3 * q / (p * mm)))) / 3
            r = [z for z in (mm * math.cos(t - 2 * math.pi * k / 3) - c2 / 3 for k in range(3)) if z > B]; zl, zv = min(r), max(r)
        else:
            zl = zv = cb(-q / 2 + math.sqrt(D)) + cb(-q / 2 - math.sqrt(D)) - c2 / 3
        f = lambda Z: Z - 1 - math.log(Z - B) - A / (2 * s * B) * math.log((Z + (1 + s) * B) / (Z + (1 - s) * B))
        P *= math.exp(f(zl) - f(zv))
    return P
print("Psat(CH4, 150 K) = %.6f MPa" % (psat(150) / 1e6))
