<?php
// UNTESTED here (no PHP). Usage: php summary.php data_pcsaft_numeric.csv
$lines = array_slice(file($argv[1], FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES), 1);
$n = count($lines); $mw = 0; $eps = 0; $assoc = 0;
foreach ($lines as $l) {
    $f = explode(",", $l);
    $mw += (float)$f[0]; $eps += (float)$f[3];
    if ($f[4] === "True") $assoc++;
}
printf("n=%d\n", $n);
printf("mean_molarweight=%.3f\n", $mw / $n);
printf("mean_epsilon_k=%.3f\n", $eps / $n);
printf("association_fraction=%.3f\n", $assoc / $n);
