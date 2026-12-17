'use strict';
function tests(){let n=0;const t=(v,m)=>{if(!v)throw Error(m);n++};for(let k=1;k<=20;k++){const x=k/1000,F=Math.log1p(x)-2*x/(2+x),G=(x/(1+x))**3;t(F>=G/12,"036 inequality");t(Math.abs((F-G/12)/x**4-1/8)<.02,"036 limit")}
for(let m=2;m<=9;m++)for(const a of [-2,-.5,0,1,3])for(const b of [-1,0,2]){const r=(m+1)**(-1/m),A=1/(m+2)-r**(m+1),B=1/(m+3)-r**(m+2),d=m*r**(m-1),p=a*A/d,q=(b*B-m*(m-1)/2*r**(m-2)*p*p-a*(m+1)*r**m*p)/d;t(A>0&&B>0,"037 positive");t(Math.abs(d*p/A-a)<1e-10&&Math.abs((d*q+m*(m-1)/2*r**(m-2)*p*p+a*(m+1)*r**m*p)/B-b)<1e-10,"037 inverse")}
for(let k=1;k<40;k++){const a=-3+k/10,z=(3+a)/(1-a);t(Math.abs((1+a+(a-1)*z)/(1+z)**2+((1-a)**2)/8)<1e-10,"038 slope")}
for(const x of [-.04,-.03,-.02,-.01,.01,.02,.03,.04]){const z=Math.log1p(x)-Math.sin(x)+x*x/2-x**3/2+x**4/4;t(Math.abs(z/x**5-23/120)<.01,"039 fifth")}
for(let k=-10;k<=10;k++){const a=k/10,s=1/(2*Math.sqrt(3)),m=Math.max(...[-s,s].map(x=>Math.abs((.25-x*x)*(x+.5-a))));t(Math.abs(m-1/(12*Math.sqrt(3))-Math.abs(a-.5)/6)<1e-10,"040 stability")}
function ratio(b){const f=x=>x**3-3*x+b;const bis=(l,r,inc)=>{for(let k=0;k<65;k++){const m=(l+r)/2;if((f(m)>0)===inc)r=m;else l=m}return(l+r)/2};const r=bis(-3,-1,true),s=bis(-1,1,false),v=bis(1,3,true),F=x=>x**4/4-1.5*x*x+b*x;return (F(s)-F(v))/(F(s)-F(r))}
t(Math.abs(ratio(0)-1)<1e-10,"041 ratio");for(const h of [.001,.0001,.00001])t(Math.abs((ratio(h)-ratio(-h))/(2*h)+8*Math.sqrt(3)/9)<.00001,"041 derivative");return n}
console.log('通过：'+tests());
