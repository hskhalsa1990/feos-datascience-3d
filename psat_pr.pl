use strict; use warnings; use POSIX qw(acos);
my($R,$Tc,$Pc,$w)=(8.314,190.56,4.599e6,0.011); my $PI=4*atan2(1,1);
sub cbrt{my $x=shift;return $x<0?-((-$x)**(1/3)):$x**(1/3)}
sub psat{my $T=shift;my $bb=.0778*$R*$Tc/$Pc;my $m=.37464+1.54226*$w-.26992*$w*$w;
 my $aa=.45724*$R*$R*$Tc*$Tc/$Pc*(1+$m*(1-sqrt($T/$Tc)))**2;my $s=sqrt(2);my $P=$Pc*exp(5.373*(1+$w)*(1-$Tc/$T));
 for(1..100){my $A=$aa*$P/($R*$T)**2;my $B=$bb*$P/($R*$T);my $c2=$B-1;my $c1=$A-3*$B*$B-2*$B;my $c0=-($A*$B-$B*$B-$B**3);
  my $p=$c1-$c2*$c2/3;my $q=2*$c2**3/27-$c2*$c1/3+$c0;my $D=$q*$q/4+$p**3/27;my($zl,$zv);
  if($D<0){my $mm=2*sqrt(-$p/3);my $x=3*$q/($p*$mm);$x=1 if $x>1;$x=-1 if $x<-1;my $t=acos($x)/3;
   my @r=grep{$_>$B}map{$mm*cos($t-2*$PI*$_/3)-$c2/3}(0,1,2);($zl)=sort{$a<=>$b}@r;($zv)=sort{$b<=>$a}@r;}
  else{$zl=$zv=cbrt(-$q/2+sqrt($D))+cbrt(-$q/2-sqrt($D))-$c2/3}
  my $f=sub{my $Z=shift;$Z-1-log($Z-$B)-$A/(2*$s*$B)*log(($Z+(1+$s)*$B)/($Z+(1-$s)*$B))};
  $P*=exp($f->($zl)-$f->($zv));}
 return $P}
printf("Psat(CH4, 150 K) = %.6f MPa\n",psat(150)/1e6);
