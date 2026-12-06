-- UNTESTED here (no Lua). Usage: lua summary.lua data_pcsaft_numeric.csv
local n, mw, eps, assoc = 0, 0, 0, 0
local first = true
for line in io.lines(arg[1]) do
  if first then first = false
  else
    local f = {}
    for field in (line .. ","):gmatch("([^,]*),") do f[#f + 1] = field end
    n = n + 1
    mw = mw + tonumber(f[1]); eps = eps + tonumber(f[4])
    if f[5] == "True" then assoc = assoc + 1 end
  end
end
print(string.format("n=%d", n))
print(string.format("mean_molarweight=%.3f", mw / n))
print(string.format("mean_epsilon_k=%.3f", eps / n))
print(string.format("association_fraction=%.3f", assoc / n))
