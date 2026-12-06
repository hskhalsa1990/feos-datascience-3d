#include <stdio.h>
#include <math.h>
static double lp(double Z,double A,double B){double s=sqrt(2.0);return Z-1-log(Z-B)-A/(2*s*B)*log((Z+(1+s)*B)/(Z+(1-s)*B));}
double psat(double T){
 const double R=8.314,Tc=190.56,Pc=4.599e6,w=0.011;
 double b=.0778*R*Tc/Pc,m=.37464+1.54226*w-.26992*w*w,a=.45724*R*R*Tc*Tc/Pc*pow(1+m*(1-sqrt(T/Tc)),2);
 double P=Pc*exp(5.373*(1+w)*(1-Tc/T));
 for(int i=0;i<100;i++){
  double A=a*P/pow(R*T,2),B=b*P/(R*T),c2=B-1,c1=A-3*B*B-2*B,c0=-(A*B-B*B-B*B*B);
  double p=c1-c2*c2/3,q=2*pow(c2,3)/27-c2*c1/3+c0,D=q*q/4+pow(p,3)/27,zl,zv;
  if(D<0){double mm=2*sqrt(-p/3),x=3*q/(p*mm);x=x>1?1:(x<-1?-1:x);double t=acos(x)/3;zl=1e99;zv=-1e99;
   for(int k=0;k<3;k++){double z=mm*cos(t-2*M_PI*k/3)-c2/3;if(z>B){if(z<zl)zl=z;if(z>zv)zv=z;}}}
  else zl=zv=cbrt(-q/2+sqrt(D))+cbrt(-q/2-sqrt(D))-c2/3;
  P*=exp(lp(zl,A,B)-lp(zv,A,B));}
 return P;}
int main(void){printf("Psat(CH4, 150 K) = %.6f MPa\n",psat(150)/1e6);return 0;}
