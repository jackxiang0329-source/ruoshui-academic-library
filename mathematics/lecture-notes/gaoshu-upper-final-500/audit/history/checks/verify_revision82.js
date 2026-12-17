"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function simp(fn,l,r,N=12000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(const lam of [.2,.5,1,2,4,8]){let K=simp(u=>Math.exp(-u)/(lam+u),0,40);for(const m of [20,100,500,2000]){let V=simp(u=>Math.exp(-u-u/(2*m))/(-2*m*Math.expm1(-(lam+u)/m)),0,40);near(m*(V-K/2),lam*K/4,.025,"moving remainder");}for(let j=1;j<=30;j++){let v=j/20;let E=1/(-Math.expm1(-v))-1/v-.5;ok(Math.abs(E)<=v,"global residual");}}
for(const m of [1,2,3,5,8])for(const z of [.15,.4,.7,.9]){let H=Math.atanh(Math.sqrt(z))/Math.sqrt(z),S=0;for(let k=0;k<m;k++)S+=z**k/(2*k+1);near((H-S)/z**m,simp(t=>t**(2*m)/(1-z*t*t),0,1),1e-7,"exact remainder")}
function root(fn,l,r){let fl=fn(l);if(fn(r)*fl>0)throw Error("unbracketed");for(let i=0;i<70;i++){let m=(l+r)/2;if(fn(m)*fl>0)l=m;else r=m}return(l+r)/2}
function areas(b){let fn=x=>x*x*x-3*x+b;let roots=[root(fn,-3,-1),root(fn,-1,1),root(fn,1,3)];let [r,s,t]=roots;return [simp(fn,r,s,200),-simp(fn,s,t,200)]}
let prev=Infinity;for(let j=1;j<200;j++){let b=-2+j/50,[A,B]=areas(b);ok(A>0&&B>0&&B/A<prev,"area monotone");prev=B/A;let [a,c]=areas(-b);near(A,c,1e-10,"symmetry");near(B,a,1e-10,"symmetry")}
for(const ep of [.001,.0001,.00001,.000001]){let [A,B]=areas(2-ep);near(B/(A*ep**1.5),16/(81*Math.sqrt(3)),.001,"critical area")}
const ck=k=>k<0?0:(-1)**k*2**(-(k+1)/2)*Math.sin((k+1)*Math.PI/4);
for(let m=1;m<=30;m++){let c=ck(m-1),d=c+2*ck(m),expected=(-1)**m*2**(-m/2)*Math.cos(m*Math.PI/4);
near(d,expected,1e-12,"jump coefficient");near(2*ck(m)+2*ck(m-1)+ck(m-2),0,1e-12,"recurrence");ok((Math.abs(d)<1e-12)===(m%4===2),"vanishing jump");
for(const u of [-4,-2,-.7,.6,1.2,3]){let sum=0;for(let k=0;k<m;k++)sum+=ck(k)*u**(k-m);let x=1+u;near((sum+(-c*x+d)/(1+x*x))*u**m*(1+x*x),1,1e-6*Math.max(1,Math.abs(u)**m*1e-9),"partial fractions")}
}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
