"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(a,b,t,l)=>ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(b)),l+" "+a+" != "+b);
function simp(fn,l,r,N=16000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(let z of [.1,.5,.9])for(let m of [1,3,8]){let J=simp(t=>t**(2*m)/(1-z*t*t),0,1);ok(J>=1/(2*m+1)-1e-12&&J<=1/((1-z)*(2*m+1))+1e-12,"TK013 bounds")}
for(let lam of [.2,1,3,8]){let K=simp(u=>Math.exp(-u)/(lam+u),0,45);ok(lam*K>0&&lam*K<1,"TK013 constant");for(let m of [100,500,2000]){let J=simp(u=>Math.exp(-u-u/(2*m))/(-2*m*Math.expm1(-(lam+u)/m)),0,45);near(m*(J-K/2),lam*K/4,.01,"TK013 next")}}
let t=[0,1];for(let k=2;k<=50;k++){let s=0;for(let i=1;i<k;i++)s+=t[i]*t[k-i];t[k]=s/(2*k-1);ok(t[k]>0,"TK014 positive")}let c=k=>t[k]/(2*k)*(1-1/(2**(2*k)-1));near(c(1),1/3,1e-12,"TK014 c1");near(c(2),7/90,1e-12,"TK014 c2");
for(let x of [.1,.3,.5,.9,1.1]){let s=0;for(let k=1;k<=50;k++)s+=c(k)*x**(2*k);near(s,Math.log(Math.tan(x)/x),1e-10,"TK014 sum")}
function h(r){return -r*Math.sin(2*Math.PI*r)}
function root(a,b){for(let j=0;j<70;j++){let c=(a+b)/2;if(Math.tan(2*Math.PI*c)+2*Math.PI*c>0)b=c;else a=c}return(a+b)/2}
let r1=root(.250001,.5),r2=root(.750001,1);
for(let i=0;i<=400;i++){let r=i/400;ok(h(r)>=h(r1)-1e-12&&h(r)<=h(r2)+1e-12,"TK015 extrema")}
for(let n of [10,100,1000])for(let r of [0,.125,.25,.5,.75,.875]){let x=1/(n+r),A=(1-r*x)*Math.sin(2*Math.PI*r);near((A-Math.sin(2*Math.PI*r))/x,h(r),1e-12,"TK015 exact")}
for(let theta of [.1,.5,1,2,3,Math.PI-.001])for(let n=1;n<=12;n++){let h=2**(-(n-1)),z=theta*h;let v=4*Math.sin(z/2)**2/(h*h),err=theta*theta-v;ok(err>=-1e-12&&err<=Math.PI**4*h*h/12+1e-12,"TK016 bound");if(n>=6&&n<=9)near(err/(h*h),theta**4/12,.005,"TK016 sharp")}
for(let n of [1e3,1e5,1e8,1e12,1e20,1e40,1e100]){let L=Math.log(n),ell=Math.log(L),a=0,b=L;for(let j=0;j<100;j++){let u=(a+b)/2;let v=Math.log(u/n)-n*Math.log1p(-u/n);if(v>0)b=u;else a=u}let u=(a+b)/2;near(u+Math.log(u)-L,-( -n*Math.log1p(-u/n)-u),1e-10,"TK017 equation");ok(u<=L&&u>L-ell,"TK017 bounds");if(n>=1e8)near((u-L+ell)*L/ell,1,.16,"TK017 scale")}
for(let x of [.001,.01,.1,.5,1,2,5,20,100,1000]){let v=simp(t=>t*t/(1+x*t),0,1);ok(v>1/(3+2.25*x)&&v<1/(3+2*x),"TK018 sandwich");if(x===.001)near((1/v-3)/x,2.25,.001,"TK018 lower sharp");if(x===1000)near((1/v-3)/x,2,.002,"TK018 upper sharp")}
for(let k of [10,100,1000]){let e=simp(s=>Math.log1p(s/k),0,1)-.5*Math.log1p(1/k);near(k*k*e,1/12,.01,"TK019 local error")}
for(let n of [10,100,1000]){let s=0;for(let k=n;k<100000;k++){let u=1/k; // stable Taylor for exact trapezoid residual
let e=0;for(let j=2;j<=10;j++)e+=(-1)**(j+1)*u**j/j*(1/(j+1)-.5);s+=e}near(n*(s+1/(12*100000)),1/12,.005,"TK019 tail")}
for(let n of [100,1000,10000])for(let t of [0,.25,.5,1,1.5,2]){let m=Math.floor(t*Math.sqrt(n)),v=0;for(let j=1;j<=m;j++)v+=Math.log1p(-(j-1)/n)-Math.log1p(j/n);let s=m/Math.sqrt(n);near(n*(v+m*m/n),s*s/2-s**4/6,.3/Math.sqrt(n)+.005,"TK020 uniform correction")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
