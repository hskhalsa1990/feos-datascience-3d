-- Standard SQL (TESTED with SQLite via python3 sqlite3 module).
-- Load data first:  sqlite3 pcsaft.db ".mode csv" ".import --skip 1 data_pcsaft_numeric.csv pcsaft"
CREATE TABLE IF NOT EXISTS pcsaft (
    molarweight REAL, m REAL, sigma REAL, epsilon_k REAL, has_association TEXT
);
SELECT
    COUNT(*)                                             AS n,
    ROUND(AVG(molarweight), 3)                           AS mean_molarweight,
    ROUND(AVG(epsilon_k), 3)                             AS mean_epsilon_k,
    ROUND(AVG(CASE WHEN has_association = 'True' THEN 1.0 ELSE 0.0 END), 3) AS association_fraction
FROM pcsaft;
