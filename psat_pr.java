public class Psat{
 static double lp(double Z,double A,double B){double s=Math.sqrt(2);return Z-1-Math.log(Z-B)-A/(2*s*B)*Math.log((Z+(1+s)*B)/(Z+(1-s)*B));}
 static double psat(double T){double R=8.314,Tc=190.56,Pc=4.599e6,w=0.011;
  double b=.0778*R*Tc/Pc,m=.37464+1.54226*w-.26992*w*w,a=.45724*R*R*Tc*Tc/Pc*Math.pow(1+m*(1-Math.sqrt(T/Tc)),2);
  double P=Pc*Math.exp(5.373*(1+w)*(1-Tc/T));
  for(int i=0;i<100;i++){double A=a*P/Math.pow(R*T,2),B=b*P/(R*T),c2=B-1,c1=A-3*B*B-2*B,c0=-(A*B-B*B-B*B*B);
   double p=c1-c2*c2/3,q=2*Math.pow(c2,3)/27-c2*c1/3+c0,D=q*q/4+Math.pow(p,3)/27,zl,zv;
   if(D<0){double mm=2*Math.sqrt(-p/3),t=Math.acos(Math.max(-1,Math.min(1,3*q/(p*mm))))/3;zl=1e99;zv=-1e99;
    for(int k=0;k<3;k++){double z=mm*Math.cos(t-2*Math.PI*k/3)-c2/3;if(z>B){zl=Math.min(zl,z);zv=Math.max(zv,z);}}}
   else zl=zv=Math.cbrt(-q/2+Math.sqrt(D))+Math.cbrt(-q/2-Math.sqrt(D))-c2/3;
   P*=Math.exp(lp(zl,A,B)-lp(zv,A,B));}
  return P;}
 public static void main(String[] x){System.out.printf("Psat(CH4, 150 K) = %.6f MPa%n",psat(150)/1e6);}}
