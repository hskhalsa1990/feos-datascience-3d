% UNTESTED here (no MATLAB/Octave). Usage: summary('data_pcsaft_numeric.csv')
function summary(path)
  T = readtable(path);
  fprintf('n=%d\n', height(T));
  fprintf('mean_molarweight=%.3f\n', mean(T.molarweight));
  fprintf('mean_epsilon_k=%.3f\n', mean(T.epsilon_k));
  fprintf('association_fraction=%.3f\n', mean(strcmp(string(T.has_association), 'True')));
end
