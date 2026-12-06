(* UNTESTED here (no Wolfram Engine). Run: wolframscript -file summary.wl data_pcsaft_numeric.csv *)
path = $ScriptCommandLine[[2]];
rows = Rest[Import[path, "CSV"]];
n = Length[rows];
mw = Mean[rows[[All, 1]]];
eps = Mean[rows[[All, 4]]];
assoc = Count[rows[[All, 5]], "True"]/n;
Print["n=", n];
Print["mean_molarweight=", NumberForm[N[mw], {10, 3}]];
Print["mean_epsilon_k=", NumberForm[N[eps], {10, 3}]];
Print["association_fraction=", NumberForm[N[assoc], {10, 3}]];
