cbrt <- function(x) sign(x) * abs(x)^(1/3)
psat <- function(T) {
  R <- 8.314; Tc <- 190.56; Pc <- 4.599e6; w <- 0.011
  b <- 0.0778 * R * Tc / Pc; m <- 0.37464 + 1.54226 * w - 0.26992 * w^2
  a <- 0.45724 * R^2 * Tc^2 / Pc * (1 + m * (1 - sqrt(T / Tc)))^2
  s <- sqrt(2); P <- Pc * exp(5.373 * (1 + w) * (1 - Tc / T))
  for (i in 1:100) {
    A <- a * P / (R * T)^2; B <- b * P / (R * T)
    c2 <- B - 1; c1 <- A - 3 * B^2 - 2 * B; c0 <- -(A * B - B^2 - B^3)
    p <- c1 - c2^2 / 3; q <- 2 * c2^3 / 27 - c2 * c1 / 3 + c0; D <- q^2 / 4 + p^3 / 27
    if (D < 0) {
      mm <- 2 * sqrt(-p / 3); t <- acos(max(-1, min(1, 3 * q / (p * mm)))) / 3
      r <- mm * cos(t - 2 * pi * (0:2) / 3) - c2 / 3; r <- r[r > B]
      zl <- min(r); zv <- max(r)
    } else {
      zl <- cbrt(-q / 2 + sqrt(D)) + cbrt(-q / 2 - sqrt(D)) - c2 / 3; zv <- zl
    }
    f <- function(Z) Z - 1 - log(Z - B) - A / (2 * s * B) * log((Z + (1 + s) * B) / (Z + (1 - s) * B))
    P <- P * exp(f(zl) - f(zv))
  }
  P
}
cat(sprintf("Psat(CH4, 150 K) = %.6f MPa\n", psat(150) / 1e6))
