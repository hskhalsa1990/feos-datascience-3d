// UNTESTED here (no Dart). Run: dart run summary.dart data_pcsaft_numeric.csv
import 'dart:io';

void main(List<String> args) {
  final rows = File(args[0]).readAsLinesSync().skip(1).where((l) => l.isNotEmpty)
      .map((l) => l.split(',')).toList();
  final n = rows.length;
  final mw = rows.map((r) => double.parse(r[0])).reduce((a, b) => a + b) / n;
  final eps = rows.map((r) => double.parse(r[3])).reduce((a, b) => a + b) / n;
  final assoc = rows.where((r) => r[4] == 'True').length / n;
  print('n=$n');
  print('mean_molarweight=${mw.toStringAsFixed(3)}');
  print('mean_epsilon_k=${eps.toStringAsFixed(3)}');
  print('association_fraction=${assoc.toStringAsFixed(3)}');
}
