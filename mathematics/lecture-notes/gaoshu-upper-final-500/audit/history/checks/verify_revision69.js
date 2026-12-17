"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simpson(f,l,r,n=2000){if(l===r)return 0;let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
function bisect(f,l,r){let fl=f(l);for(let i=0;i<80;i++){let m=(l+r)/2,fm=f(m);if(Math.sign(fm)===Math.sign(fl)){l=m;fl=fm}else r=m}return(l+r)/2}
function W(s,c){return c<=s/2?.75*s*s-c*s:c<=.75*s?(s-c)**2:c<=s?(c-s/2)**2:c*s-.75*s*s}
for(const s of [.1,.5,1,2,5])for(let j=0;j<=40;j++){let c=s*j/20,r1=Math.abs(c-s/2),r2=Math.abs(c-s),hi=Math.max(r1,r2),lo=c>=s/2&&c<=s?0:Math.min(r1,r2);near(W(s,c),hi*hi-lo*lo,1e-13,"cross section")}
function V(c){let points=[0,c,4*c/3,2*c,Math.max(50,2*c+30)];return points.slice(1).reduce((a,b,i)=>a+simpson(s=>Math.exp(-s)*W(s,c),points[i],b,4000),0)}
near(V(0),1.5,1e-9,"initial volume");near((V(.0001)-V(0))/.0001,-1,1e-5,"initial slope");
for(const c of [0,.1,.3,1,2,4,8,15])ok(V(c+.1)+V(c+.3)>2*V(c+.2),"strict convex sample");
for(const c of [15,20,30])near(V(c)-c,-1.5,1e-4,"remote volume");
const F=x=>x/((1+x*x)*Math.log(Math.E+x*x));const f=x=>(1-x*x)/((1+x*x)**2*Math.log(Math.E+x*x))-2*x*x/((1+x*x)*(Math.E+x*x)*Math.log(Math.E+x*x)**2);
for(const x of [.1,.5,1,2,5,10,100]){near(f(x),f(-x),1e-13,"even derivative");near((F(x+1e-5)-F(x-1e-5))/2e-5,f(x),1e-8,"derivative");near(simpson(f,0,x,20000),F(x),1e-8,"primitive");}
for(const x of [10,100,1000,1e4])near(2*x*Math.log(x)*F(x),1,3/(x*x),"log tail");
let c=bisect(w=>w+Math.log(w)+1,.01,1),d=c/(2*(1+c));
function logI(n,u){return u+n*Math.log(u)+Math.log(simpson(z=>Math.exp(-z+n*Math.log1p(-z/u)),0,Math.min(u,40),8000))}
for(const n of [11,21,51,101,201,501,1001]){let lf=0;for(let k=1;k<=n;k++)lf+=Math.log(k);let u=bisect(v=>logI(n,v)-lf,.1*n,.6*n);near(logI(n,u),lf,1e-11,"zero balance");ok(Math.abs(u-c*n-d*Math.log(n))<1,"log correction bounded sample");ok(Math.abs(lf-(n*Math.log(n)-n+.5*Math.log(n)))<1,"factorial log correction")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
