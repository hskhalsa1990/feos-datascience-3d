%% UNTESTED here (no Erlang). Compile: erlc summary.erl; run: erl -noshell -s summary main data_pcsaft_numeric.csv -s init stop
-module(summary).
-export([main/1]).

main([Path]) ->
    {ok, Bin} = file:read_file(Path),
    [_Header | Lines] = binary:split(Bin, <<"\n">>, [global, trim_all]),
    Rows = [binary:split(L, <<",">>, [global]) || L <- Lines],
    N = length(Rows),
    Sum = fun(I) -> lists:sum([to_f(lists:nth(I, R)) || R <- Rows]) end,
    Assoc = length([R || R <- Rows, lists:nth(5, R) =:= <<"True">>]),
    io:format("n=~p~n", [N]),
    io:format("mean_molarweight=~.3f~n", [Sum(1) / N]),
    io:format("mean_epsilon_k=~.3f~n", [Sum(4) / N]),
    io:format("association_fraction=~.3f~n", [Assoc / N]).

to_f(B) ->
    S = binary_to_list(B),
    case string:to_float(S) of
        {F, _} when is_float(F) -> F;
        _ -> float(list_to_integer(S))
    end.
