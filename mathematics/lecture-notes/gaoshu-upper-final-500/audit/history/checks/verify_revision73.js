"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simp(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
for(const K of [.5,1,3])for(const t of [0,.13,.4,.75,.99])for(const m of [1,3,8,16]){let x=2**(t-m),P=z=>Math.sin(2*Math.PI*z)+.3*Math.cos(4*Math.PI*z),f=z=>z*z*(Math.log2(z)/4+P(Math.log2(z))+K*z/4);near(f(2*x)-4*f(x)-x*x,K*x*x*x,1e-12,"sharp dilation forcing");near(f(x)/x**2-Math.log2(x)/4-P(t),K*x/4,1e-12,"profile sharp error")}
const f=x=>x*(x*x-14*x/11+35/99),M=p=>8*(p-.5)*(p-1.5)/(99*(p+2)*(p+3)*(p+4)),a=(14/11-Math.sqrt((14/11)**2-4*35/99))/2,b=(14/11+Math.sqrt((14/11)**2-4*35/99))/2;
ok(a>0&&a<b&&b<1,"two signs");ok(M(0)>0&&M(1)<0&&M(2)>0,"counterexample signs");
for(const p of [0,.25,.5,.75,1,1.5,2,3,5,10]){near(simp(x=>x**p*f(x),0,1,8000),M(p),1e-9,"moment expression");ok(simp(x=>x===0?0:(x/b)**p*f(x)*Math.log(x/a)*Math.log(x/b),0,1)>0,"positive second weighted derivative")}
const pi=Math.PI,g=x=>Math.abs(Math.cos(x)),K=x=>x<=pi/2?pi*Math.sin(x)-2*x:pi*(2-Math.sin(x))-2*x,D=(n,x)=>g(x)-2/pi-2*K(x)/(n*pi*pi),alpha=Math.acos(2/pi),target=-2*K(alpha)/(pi*pi*Math.sin(alpha));
function piece(n,phi,p){const end=n*pi,pts=[0];for(let k=0;k<=n+1;k++){let x=pi/2+k*pi-phi;if(x>0&&x<end)pts.push(x)}pts.push(end);pts.sort((a,b)=>a-b);let sum=0;for(let i=1;i<pts.length;i++)sum+=simp(x=>x**p*g(x+phi),pts[i-1],pts[i],2000);return sum}
function bisect(fn,l,r){let fl=fn(l);for(let i=0;i<80;i++){let m=(l+r)/2,fm=fn(m);if(Math.sign(fm)===Math.sign(fl)){l=m;fl=fm}else r=m}return(l+r)/2}
for(const phi of [0,.1,.4,1,pi/2,2,2.8,pi])near(piece(1,phi,1)-pi,K(phi),1e-10,"phase moment split");
for(const n of [1,2,3,10,50,100,500]){let u=bisect(x=>D(n,x),0,pi/2),v=bisect(x=>D(n,x),pi/2,pi);near(D(n,u),0,1e-12,"max phase");near(D(n,v),0,1e-12,"min phase");for(let j=0;j<=100;j++){let x=j*pi/100;if(Math.abs(x-u)<1e-12||Math.abs(x-v)<1e-12)continue;ok((x<u||x>v)?D(n,x)>0:D(n,x)<0,"stationary sign grid")}if(n>=10){near(n*(u-alpha),target,2/n,"max shift");near(n*(v-(pi-alpha)),target,2/n,"min shift")}}
for(const n of [1,2,3])for(const phi of [.2,.8,1.8,2.5]){let h=.0001;near((piece(n,phi+h,2)-piece(n,phi-h,2))/(2*h)/(n*n*pi*pi),D(n,phi),1e-7,"split phase derivative");near(g(phi)-2*piece(n,phi,1)/(n*n*pi*pi),D(n,phi),1e-10,"derivative identity")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
