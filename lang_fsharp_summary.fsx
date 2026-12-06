// UNTESTED here (no F#). Run: dotnet fsi summary.fsx data_pcsaft_numeric.csv
open System
open System.IO
let path = fsi.CommandLineArgs.[1]
let rows =
    File.ReadAllLines path |> Array.skip 1 |> Array.filter (fun l -> l <> "")
    |> Array.map (fun l -> l.Split ',')
let n = float rows.Length
let mean i = (rows |> Array.sumBy (fun r -> Double.Parse(r.[i], Globalization.CultureInfo.InvariantCulture))) / n
printfn "n=%d" rows.Length
printfn "mean_molarweight=%.3f" (mean 0)
printfn "mean_epsilon_k=%.3f" (mean 3)
printfn "association_fraction=%.3f" (float (rows |> Array.filter (fun r -> r.[4] = "True") |> Array.length) / n)
