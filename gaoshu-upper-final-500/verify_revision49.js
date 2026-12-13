"use strict";
const count=(()=>{
// Finite checks, not proofs of general statements.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function simpson(f,a,b,n=2000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
for(let k=-50;k<=50;k++){const u=k/100;ok(Math.abs(Math.log1p(u)-u+u*u/2-u**3/3)<=.5*Math.abs(u)**4+1e-15,"log remainder");}
for(const k of [1,2,5,10,100,1000]){const v=1/(2*Math.cbrt(k)),us=[2*v,-v,-v];for(const [p,factor] of [[1,0],[2,6],[3,6],[4,18]])ok(Math.abs(us.reduce((a,u)=>a+u**p,0)-factor*v**p)<1e-14,"block moments");}
const F=(a,x)=>x+a*x/(1+x*x);
const der=(a,x)=>1+a*(1-x*x)/(1+x*x)**2;
for(const a of [0,1,4,8,9,16,32])for(const x of [0,.5,1,Math.sqrt(3),2,3,5])ok(Math.abs(der(a,x)-(x**4+(2-a)*x*x+1+a)/(1+x*x)**2)<1e-12,"rational derivative");
for(const a of [8.01,8.1,9,16,32]){const d=Math.sqrt(a*(a-8)),lo=Math.sqrt((a-2-d)/2),hi=Math.sqrt((a-2+d)/2);ok(Math.abs(der(a,lo))<1e-12&&Math.abs(der(a,hi))<1e-12,"critical roots");ok(der(a,lo/2)>0&&der(a,(lo+hi)/2)<0&&der(a,2*hi)>0,"monotone branches");ok(F(a,lo)>F(a,hi)&&F(a,hi)>0,"critical heights");}
for(const e of [.01,.001,.0001,.00001]){const a=8+e,d=Math.sqrt(a*(a-8)),lo=Math.sqrt((a-2-d)/2),hi=Math.sqrt((a-2+d)/2);const gap=-simpson(x=>der(a,x),lo,hi);ok(Math.abs(gap/e**1.5-1/(6*Math.sqrt(6)))<.002,"gap coefficient");}
for(const [a,b] of [[2,1],[3,2],[5,1],[1.01,1],[10,3]]){
const D=a*a-b*b,A=D/a,B=D/b;
for(const t of [0,.1,.5,1,1.5,2,3,4,5,6]){const c=Math.cos(t),s=Math.sin(t),v2=a*a*s*s+b*b*c*c;ok(Math.abs(a*c-v2*c/a-A*c**3)<1e-11,"center x");ok(Math.abs(b*s-v2*s/b+B*s**3)<1e-11,"center y");}
const len=12*simpson(t=>Math.sin(t)*Math.cos(t)*Math.sqrt(A*A*Math.cos(t)**2+B*B*Math.sin(t)**2),0,Math.PI/2);
ok(Math.abs(len-4*(a**3-b**3)/(a*b))<1e-8,"evolute length");
const area=12*A*B*simpson(t=>Math.cos(t)**4*Math.sin(t)**2,0,Math.PI/2);
ok(Math.abs(area-3*Math.PI*D*D/(8*a*b))<1e-8,"evolute area");
}
return checks;
})();
console.log(count+' finite checks passed');
