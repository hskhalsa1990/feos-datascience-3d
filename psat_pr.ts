const R: number=8.314,Tc: number=190.56,Pc: number=4.599e6,w: number=0.011;
function psat(T: number): number{const b=.0778*R*Tc/Pc,m=.37464+1.54226*w-.26992*w*w,a=.45724*R*R*Tc*Tc/Pc*(1+m*(1-Math.sqrt(T/Tc)))**2,s=Math.SQRT2;
 let P=Pc*Math.exp(5.373*(1+w)*(1-Tc/T));
 for(let i=0;i<100;i++){const A=a*P/(R*T)**2,B=b*P/(R*T),c2=B-1,c1=A-3*B*B-2*B,c0=-(A*B-B*B-B**3),p=c1-c2*c2/3,q=2*c2**3/27-c2*c1/3+c0,D=q*q/4+p**3/27;let zl: number,zv: number;
  if(D<0){const mm=2*Math.sqrt(-p/3),t=Math.acos(Math.max(-1,Math.min(1,3*q/(p*mm))))/3,r=[0,1,2].map(k=>mm*Math.cos(t-2*Math.PI*k/3)-c2/3).filter(z=>z>B);zl=Math.min(...r);zv=Math.max(...r)}
  else zl=zv=Math.cbrt(-q/2+Math.sqrt(D))+Math.cbrt(-q/2-Math.sqrt(D))-c2/3;
  const f=(Z: number): number=>Z-1-Math.log(Z-B)-A/(2*s*B)*Math.log((Z+(1+s)*B)/(Z+(1-s)*B));P*=Math.exp(f(zl)-f(zv))}
 return P}
console.log('Psat(CH4, 150 K) = '+(psat(150)/1e6).toFixed(6)+' MPa');
