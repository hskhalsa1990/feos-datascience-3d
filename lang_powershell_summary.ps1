# UNTESTED here (no PowerShell). Usage: pwsh summary.ps1 data_pcsaft_numeric.csv
param([string]$Path)
$rows = Import-Csv $Path
$n = $rows.Count
$mw = ($rows | Measure-Object -Property molarweight -Average).Average
$eps = ($rows | Measure-Object -Property epsilon_k -Average).Average
$assoc = @($rows | Where-Object { $_.has_association -eq 'True' }).Count
"n=$n"
"mean_molarweight=" + $mw.ToString("F3", [Globalization.CultureInfo]::InvariantCulture)
"mean_epsilon_k=" + $eps.ToString("F3", [Globalization.CultureInfo]::InvariantCulture)
"association_fraction=" + ($assoc / $n).ToString("F3", [Globalization.CultureInfo]::InvariantCulture)
