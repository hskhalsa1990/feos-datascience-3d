#!/usr/bin/env perl
# Usage: perl summary.pl data_pcsaft_numeric.csv   (TESTED)
use strict; use warnings;
open(my $fh, '<', $ARGV[0]) or die $!;
scalar <$fh>;
my ($n, $mw, $eps, $a) = (0, 0, 0, 0);
while (<$fh>) {
    chomp; next unless length;
    my @f = split /,/;
    $mw += $f[0]; $eps += $f[3]; $a++ if $f[4] eq 'True'; $n++;
}
printf "n=%d\nmean_molarweight=%.3f\nmean_epsilon_k=%.3f\nassociation_fraction=%.3f\n",
    $n, $mw/$n, $eps/$n, $a/$n;
