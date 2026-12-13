"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function simp(fn,l,r,N=4000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
function perms(a,cb,k=0){if(k===a.length){cb(a);return}for(let j=k;j<a.length;j++){[a[k],a[j]]=[a[j],a[k]];perms(a,cb,k+1);[a[k],a[j]]=[a[j],a[k]]}}
for(let n=2;n<=6;n++){let a=Array.from({length:n},(_,i)=>i+1),S=b=>b.reduce((s,v,i)=>s+1/(1+(i+1)*v/n**2),0)/n,L=S(a),U=S(a.slice().reverse());perms(a,b=>ok(S(b)>=L-1e-13&&S(b)<=U+1e-13,"permutation"))}
for(let n of [100,500,2000]){let L=0,U=0;for(let k=1;k<=n;k++){L+=1/(1+(k/n)**2)/n;U+=1/(1+k*(n+1-k)/n**2)/n}near(n*(L-Math.PI/4),-.25,.001,"minimum correction");near(n*(U-4*Math.atanh(1/Math.sqrt(5))/Math.sqrt(5)),-.5*simp(t=>1/(1+t*(1-t))**2,0,1),.005,"maximum correction")}
let A=[1];function bin(n,k){let v=1;for(let i=1;i<=k;i++)v*=(n-i+1)/i;return v}
for(let k=0;k<9;k++)A.push(A.reduce((s,v,j)=>s+bin(k,j)*v,0));ok(A.join(",")==="1,1,2,5,15,52,203,877,4140,21147","jet sequence");
for(let m=1;m<=3;m++)for(let x of [.02,.01,.005]){let z=Math.log1p(x),sum=0,fac=1;for(let k=0;k<=m;k++){if(k)fac*=k;sum+=A[k]*z**k/fac}near((Math.exp(x)-sum)*fac*(m+1)/x**(m+1),A[m+1],.09,"jump leading term")}
let t=[0,1];for(let k=2;k<=70;k++){let s=0;for(let i=1;i<k;i++)s+=t[i]*t[k-i];t[k]=s/(2*k-1);ok(t[k]>0,"positive tangent coefficient")}
for(let x of [.1,.3,.6,.9,1.2]){let s=0;for(let k=1;k<t.length;k++)s+=t[k]/(2*k)*(1-1/(2**(2*k)-1))*x**(2*k);near(s,Math.log(Math.tan(x)/x),1e-11,"log coefficient sum")}
const F=(a,x)=>{let u=x/Math.sqrt(x*x+a);return a===1?u:a>1?Math.atan(Math.sqrt(a-1)*u)/Math.sqrt(a-1):Math.atanh(Math.sqrt(1-a)*u)/Math.sqrt(1-a)};
for(let a of [.1,.5,1,2,4])for(let x of [-2,-.5,.5,2])near(F(a,x),simp(v=>1/((1+v*v)*Math.sqrt(v*v+a)),0,x),1e-10,"primitive");
for(let a of [1e-3,1e-4,1e-5])for(let s of [.2,1,3]){near((F(a,s*Math.sqrt(a))-Math.asinh(s))/a,-(s*Math.sqrt(1+s*s)-Math.asinh(s))/2,.025,"inner correction");let x=s;let w=Math.sqrt(1-a)/Math.sqrt(1+a/x**2);let stable=(Math.log1p(w)+.5*Math.log((1+a/x**2)/(a*(1+1/x**2))))/Math.sqrt(1-a); // atanh w via 1-w^2
near(stable,F(a,x),1e-10,"stable outer identity");ok(Math.abs(stable-.5*Math.log(1/a)-Math.log(2*x/Math.sqrt(1+x*x))-.25*a*Math.log(1/a))<=a*(3+1/x**2),"outer O(a) residual")}
for(let N of [10,100,1000])for(let v of [0,.1,.3,.5,.75]){let Q=0;for(let k=0;k<300;k++)Q+=(1-v)*v**k*N/(N+k);let E=N*(Q-1)+v/(1-v);ok(E>=-1e-10&&E<=v*(1+v)/(N*(1-v)**2)+1e-9,"geometric tail bound")}
for(let m of [1,2,3,5])for(let x of [.25,.5,.8,1.2,2,4]){let v=((1-x*x)/(1+x*x))**2;let F=-.5*simp(w=>w**m/(1-w),0,v);near(F,simp(t=>((1-t*t)/(1+t*t))**(2*m+1)/t,1,x),1e-9,"rational primitive")}
function scaledA(x){return simp(u=>Math.exp(-2*u+u*u/(x*x)),0,Math.min(x*x,40))*2}
for(let x of [8,16,32])for(let lam of [.2,1,3,5]){let c=.5*Math.log1p(lam),h0=0,h1=2*c/x+.01;for(let k=0;k<60;k++){let h=(h0+h1)/2,y=x+h,ratio=Math.exp(y*y-x*x)*x/y*scaledA(y)/scaledA(x);if(ratio>1+lam)h1=h;else h0=h}let h=(h0+h1)/2;near(x**3*(h-c/x),(c-c*c)/2,.025,"inverse window")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
