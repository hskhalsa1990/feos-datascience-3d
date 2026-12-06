# UNTESTED here (no Elixir). Usage: elixir summary.exs data_pcsaft_numeric.csv
[_header | lines] = File.read!(hd(System.argv())) |> String.split("\n", trim: true)
rows = Enum.map(lines, &String.split(&1, ","))
n = length(rows)
to_f = fn s -> {f, _} = Float.parse(s); f end
mw = Enum.sum(Enum.map(rows, &to_f.(Enum.at(&1, 0)))) / n
eps = Enum.sum(Enum.map(rows, &to_f.(Enum.at(&1, 3)))) / n
assoc = Enum.count(rows, &(Enum.at(&1, 4) == "True")) / n
IO.puts("n=#{n}")
IO.puts("mean_molarweight=#{:erlang.float_to_binary(mw, decimals: 3)}")
IO.puts("mean_epsilon_k=#{:erlang.float_to_binary(eps, decimals: 3)}")
IO.puts("association_fraction=#{:erlang.float_to_binary(assoc, decimals: 3)}")
