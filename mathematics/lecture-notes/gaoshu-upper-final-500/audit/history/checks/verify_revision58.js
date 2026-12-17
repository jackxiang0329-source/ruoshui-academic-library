"use strict";
const count=(()=>{
// Finite independent numerical checks, not proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=2000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
function g(x){let t=x>1?x-Math.log(x):Math.exp(x);for(let k=0;k<30;k++){let u=t-(t+Math.log(t)-x)/(1+1/t);if(u<=0)u=t/2;t=u;}return t;}
for(const x of [-20,-10,-2,0,1,2,10,50,100,500,1000]){
 const t=g(x);ok(close(t+Math.log(t),x,1e-11),"inverse");
 const F=z=>{const w=g(z);return w+w*w/2;};
 ok(close((F(x+1e-4)-F(x-1e-4))/2e-4,t,1e-7),"primitive derivative");
}
for(const x of [100,200,500,1000,2000,5000]){
 const l=Math.log(x);let eta=l/x;for(let k=0;k<30;k++)eta=-Math.log1p(-(l-eta)/x);
 const appr=l/x+(l*l/2-l)/(x*x);
 ok(Math.abs(eta-appr)<2*l**3/x**3,"inverse remainder");
 // Stable normalized residual, using the implicit equation and subtracting the first term.
 const rem=(x*eta-l)+(1-l)*eta+eta*eta/2;
 ok(Math.abs(x*rem/(l*l)+.5)<4*l/x,"primitive scaled error");
}
for(const a of [.05,.1,.2,.5,1,2,5,10]){
 const J=a/(-Math.expm1(-a))*simpson(t=>Math.exp(-a*t)*t*(1-t),0,1,4000);
 const exact=(1+Math.exp(-a))/(a*(-Math.expm1(-a)))-2/(a*a);
 ok(close(J,exact,1e-9),"Abel closed form");
 if(a<=.5)ok(Math.abs((J-1/6+a*a/360)/a**4-1/15120)<2e-6,"fourth coefficient");
}
const force=x=>Math.exp(-Math.abs(x-1))+Math.exp(-Math.abs(x+1));
for(const h of [.1,.3,.5,.8,.9,.99,1,1.1,2,4]){
 const s=h<1?.5*Math.log1p(Math.exp(2)-Math.exp(2*h)):0;
 ok(close(force(s+h),force(s-h)),"critical centre");
 for(let i=1;i<=100;i++){
 const t=i*(h+2)/100,der=force(t+h)-force(t-h);
 if(t<s-1e-10)ok(der>0,"positive slope");else if(t>s+1e-10)ok(der<0,"negative slope");
 }
 if(h<1){ok(s>1-h&&s<1+h,"middle segment");}
}
for(const d of [.01,.001,.0001,.00001]){
 const s=.5*Math.log1p(-Math.exp(2)*Math.expm1(-2*d));
 ok(Math.abs(s/d-Math.exp(2))<70*d,"linear bifurcation");
}
return checks;
})();
console.log(count+' finite checks passed');
