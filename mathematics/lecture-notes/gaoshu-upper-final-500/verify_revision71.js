"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simpson(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
function bisect(f,l,r){let fl=f(l);for(let i=0;i<80;i++){let m=(l+r)/2,fm=f(m);if(Math.sign(fm)===Math.sign(fl)){l=m;fl=fm}else r=m}return(l+r)/2}
function binom(n,k){let v=1;for(let j=1;j<=k;j++)v*= (n-j+1)/j;return v}
function fact(n){let v=1;for(let j=2;j<=n;j++)v*=j;return v}
for(let n=2;n<=8;n++){let J=j=>simpson(t=>Math.sin(t)**(2*j)*Math.cos(t)**(2*n-2-2*j),0,Math.PI/2);near(J(0),Math.PI/2*binom(2*n-2,n-1)/4**(n-1),1e-11,"base moment");near(J(1)/J(0),1/(2*n-3),1e-11,"moment ratio");for(const b of [.5,1,3])for(const delta of [.001,.01,.1]){let eta=delta/(2*b+delta),C=Math.PI/Math.sqrt(2*b)*binom(2*n-2,n-1)/4**(n-1),s=0;for(let j=0;j<n;j++)s+=binom(n-1,j)*eta**j*J(j);let scaled=2*s/Math.sqrt(2*b+delta);let direct=simpson(x=>(delta/(delta+2*b*Math.sin(x/2)**2))**n/Math.sqrt(delta),0,Math.PI,20000);near(direct,scaled,1e-9,"scaled integral");near((scaled/C-1)/delta,1/(4*b*(2*n-3)),delta/(b*b),"critical correction")}}
const T=2*Math.PI,f=t=>Math.sin(t);
for(let m=2;m<=6;m++){const G=x=>simpson(t=>(x-t)**(m-1)*f(t),0,x,8000)/fact(m-1);let M=Array.from({length:m},(_,j)=>simpson(t=>(T-t)**j*f(t),0,T));for(const x of [-3,-1,0,.5,2,5]){let D=M.reduce((s,v,j)=>s+v*x**(m-1-j)/(fact(j)*fact(m-1-j)),0);near(G(x+T)-G(x),D,2e-8,"period shift")}}
for(const a of [.001,.002,.005,.01,.05,.1,.2,.4]){let H=x=>simpson(t=>t*t*Math.exp(-t*t),0,x)/simpson(t=>Math.exp(-t*t),0,x);let r=bisect(x=>H(x)-a,1e-6,8);near(H(r),a,1e-11,"positive root");ok(r>Math.sqrt(a),"simple positive root");if(a<=.01)near((r*r-3*a)/(a*a),2.4,12*a,"small a correction")}
const A=x=>simpson(t=>Math.exp(-t*t),0,x,8000),Ai=Math.sqrt(Math.PI)/2;
for(const L of [8,12,20,40,80]){let r=bisect(x=>x*x-L-Math.log(x)+Math.log(A(x)),.5,2*Math.sqrt(L));near(r*r-L-Math.log(r)+Math.log(A(r)),0,1e-10,"escape balance");near(r*r-L-.5*Math.log(L),-Math.log(Ai),2*Math.log(L)/L,"escape finite part")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
