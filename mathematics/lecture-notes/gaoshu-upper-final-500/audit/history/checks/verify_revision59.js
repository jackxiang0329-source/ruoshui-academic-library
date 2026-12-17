"use strict";
const count=(()=>{
// Independent finite checks, not general proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=1000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
for(const h of [.13,.21,.31,.4,.6,2/3,.9]){
 const c=Math.cos(2*Math.PI/h)-1,f=x=>Math.cos(2*Math.PI*x/h)-1-c*x;
 ok(close(f(0),0)&&close(f(1),0)&&c<0,"counterexample endpoints");
 for(let i=0;i<=20;i++){const x=(1-h)*i/20;ok(close(f(x+h)-f(x),-c*h)&&f(x+h)>f(x),"strict difference");}
}
for(let n=1;n<=20;n++)for(const f of [x=>x*(1-x),x=>Math.sin(6*Math.PI*x),x=>x*x*(1-x)*Math.cos(7*x)]){
 const ar=Array.from({length:n},(_,k)=>f((k+1)/n)-f(k/n));
 ok(close(ar.reduce((s,x)=>s+x,0),0),"telescoping");
 ok(Math.min(...ar)<=1e-12&&Math.max(...ar)>=-1e-12,"opposite signs");
}
function gcd(m,n){while(n){const r=m%n;m=n;n=r;}return m;}
for(let m=1;m<=12;m++)for(let n=1;n<=12;n++){
 const d=gcd(m,n),p=m/d,q=n/d,N=p*q,seen=new Set();let I=0,K=0;
 for(let k=0;k<N;k++){
  const i=k%q,j=k%p;seen.add(i+","+j);
  // Simpson with 2 subintervals is exact for the quadratic integrands.
  I+=simpson(t=>((i+t)/q-.5)*((j+t)/p-.5),0,1,2)/N;
  K+=simpson(t=>((i+t)/q-(j+t)/p)**2,0,1,2)/N;
 }
 ok(seen.size===N,"residue bijection");ok(close(I,d*d/(12*m*n)),"covariance");ok(close(K,1/6-d*d/(6*m*n)),"square distance");
 ok((Math.abs(K)<1e-12)===(m===n),"zero condition");
}
for(const a of [0,.1,.25,.5,.8,.9,.99]){
 const z=(a+Math.sqrt(2-a*a))/2;
 ok(a<z&&z<1&&close((z-a)**2,1-z*z),"interface");
 const V=Math.PI*((z-a)**3/3+2/3-z+z**3/3);
 const num=Math.PI*(simpson(t=>(t-a)**2,a,z)+simpson(t=>1-t*t,z,1));
 ok(close(V,num),"volume");
}
for(const d of [.1,.01,.001,.0001,.00001]){
 const U=1/(1+d+Math.sqrt(1+2*d-d*d));
 ok(Math.abs(U-.5)<d,"interface scale");
 const deficit=Math.PI*simpson(v=>1-2*v-2*d*v+2*d*d*v*v,0,U);
 ok(Math.abs(deficit-Math.PI/4)<Math.PI*d,"fourth coefficient");
}
return checks;
})();
console.log(count+' finite checks passed');
