def psat(t)
  r, tc, pc, w = 8.314, 190.56, 4.599e6, 0.011
  b = 0.0778 * r * tc / pc; m = 0.37464 + 1.54226 * w - 0.26992 * w * w
  a = 0.45724 * r * r * tc * tc / pc * (1 + m * (1 - Math.sqrt(t / tc)))**2
  s = Math.sqrt(2); p = pc * Math.exp(5.373 * (1 + w) * (1 - tc / t))
  100.times do
    aa = a * p / (r * t)**2; bb = b * p / (r * t)
    c2 = bb - 1; c1 = aa - 3 * bb * bb - 2 * bb; c0 = -(aa * bb - bb * bb - bb**3)
    pp = c1 - c2 * c2 / 3; q = 2 * c2**3 / 27 - c2 * c1 / 3 + c0; d = q * q / 4 + pp**3 / 27
    if d < 0
      mm = 2 * Math.sqrt(-pp / 3); th = Math.acos([[3 * q / (pp * mm), 1].min, -1].max) / 3
      rs = (0..2).map { |k| mm * Math.cos(th - 2 * Math::PI * k / 3) - c2 / 3 }.select { |z| z > bb }
      zl, zv = rs.min, rs.max
    else
      zl = zv = Math.cbrt(-q / 2 + Math.sqrt(d)) + Math.cbrt(-q / 2 - Math.sqrt(d)) - c2 / 3
    end
    f = ->(z) { z - 1 - Math.log(z - bb) - aa / (2 * s * bb) * Math.log((z + (1 + s) * bb) / (z + (1 - s) * bb)) }
    p *= Math.exp(f.(zl) - f.(zv))
  end
  p
end
puts format("Psat(CH4, 150 K) = %.6f MPa", psat(150) / 1e6)
