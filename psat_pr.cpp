#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
struct Pr{double R=8.314,Tc=190.56,Pc=4.599e6,w=0.011;
 static double lp(double Z,double A,double B){double s=std::sqrt(2.0);return Z-1-std::log(Z-B)-A/(2*s*B)*std::log((Z+(1+s)*B)/(Z+(1-s)*B));}
 double psat(double T)const{double b=.0778*R*Tc/Pc,m=.37464+1.54226*w-.26992*w*w,a=.45724*R*R*Tc*Tc/Pc*std::pow(1+m*(1-std::sqrt(T/Tc)),2);
  double P=Pc*std::exp(5.373*(1+w)*(1-Tc/T));
  for(int i=0;i<100;i++){double A=a*P/std::pow(R*T,2),B=b*P/(R*T),c2=B-1,c1=A-3*B*B-2*B,c0=-(A*B-B*B-B*B*B);
   double p=c1-c2*c2/3,q=2*std::pow(c2,3)/27-c2*c1/3+c0,D=q*q/4+std::pow(p,3)/27,zl,zv;
   if(D<0){double mm=2*std::sqrt(-p/3),t=std::acos(std::clamp(3*q/(p*mm),-1.0,1.0))/3;std::vector<double> r;
    for(int k=0;k<3;k++){double z=mm*std::cos(t-2*M_PI*k/3)-c2/3;if(z>B)r.push_back(z);}
    zl=*std::min_element(r.begin(),r.end());zv=*std::max_element(r.begin(),r.end());}
   else zl=zv=std::cbrt(-q/2+std::sqrt(D))+std::cbrt(-q/2-std::sqrt(D))-c2/3;
   P*=std::exp(lp(zl,A,B)-lp(zv,A,B));}
  return P;}};
int main(){Pr e;std::printf("Psat(CH4, 150 K) = %.6f MPa\n",e.psat(150)/1e6);}
