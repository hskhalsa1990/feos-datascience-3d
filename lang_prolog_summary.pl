% UNTESTED here (no Prolog). Run: swipl -q -g main -t halt summary.pl -- data_pcsaft_numeric.csv
:- use_module(library(readutil)).
main :-
    current_prolog_flag(argv, Argv), last(Argv, Path),
    read_file_to_string(Path, S, []),
    split_string(S, "\n", "\r ", Lines0),
    exclude(==(""), Lines0, [_Header | Lines]),
    maplist(split_string_commas, Lines, Rows),
    length(Rows, N),
    findall(MW, (member(R, Rows), nth0(0, R, A), atom_number(A, MW)), MWs), sum_list(MWs, SMW),
    findall(E, (member(R, Rows), nth0(3, R, B), atom_number(B, E)), Es), sum_list(Es, SE),
    include([R]>>(nth0(4, R, "True")), Rows, AssocRows), length(AssocRows, NA),
    format("n=~d~n", [N]),
    MeanMW is SMW / N, format("mean_molarweight=~3f~n", [MeanMW]),
    MeanE is SE / N, format("mean_epsilon_k=~3f~n", [MeanE]),
    FA is NA / N, format("association_fraction=~3f~n", [FA]).
split_string_commas(L, F) :- split_string(L, ",", "", F).
