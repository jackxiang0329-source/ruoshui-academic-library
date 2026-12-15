"use strict";
const count=(()=>{
// Independent finite checks; general proofs are in the solutions.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=10000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
const X=t=>t*t*t-3*t,Y=t=>t**4-2*t*t;
for(const t of [-Math.sqrt(3),Math.sqrt(3)]){ok(close(X(t),0)&&close(Y(t),3),"self crossing");ok(close(Math.abs(4*t/3),4/Math.sqrt(3)),"crossing slope");}
for(const t of [-1,1])for(const h of [-.1,-.01,-.001,.001,.01,.1]){
 const dx=X(t+h)-X(t),dy=Y(t+h)-Y(t);
 ok(close(dx,3*t*h*h+h**3),"singular x");ok(close(dy,4*h*h+4*t*h**3+h**4),"singular y");
 ok(close(dy-4*t*dx/3,8*t*h**3/3+h**4),"tangent deviation");
}
const u=(1-1/Math.sqrt(3))/2,v=(1+1/Math.sqrt(3))/2,m=k=>(u**k+v**k)/2;
for(let k=0;k<4;k++)ok(close(m(k),1/(k+1)),"moment");
ok(close(1/5-m(4),1/180),"fourth defect");
for(let k=0;k<12;k++)ok(close(m(k+2),m(k+1)-m(k)/6),"recurrence");
// Stable evaluation via exact remainder of the finite geometric expansion.
for(const x of [-.1,-.03,-.01,.01,.03,.1]){
 const e=simpson(t=>t**4/(1+x*t),0,1)-.5*(u**4/(1+x*u)+v**4/(1+x*v));
 ok(Math.abs(e-1/180)<.06*Math.abs(x),"scaled error");
}
function I(a){if(a===0)return 1;if(a<0){const d=-a;return 4/Math.sqrt(d*(4-d))*Math.atan(Math.sqrt(d/(4-d)));}const r=Math.sqrt(a/(a+4));return 2/Math.sqrt(a*(a+4))*Math.log((a+4)*(1+r)**2/4);}
let prev=Infinity;
for(const a of [-3.99,-3.9,-3,-2,-1,-.1,0,.1,1,2,10,100,1000]){
 const z=I(a);ok(close(z,simpson(x=>1/(1+a*x*(1-x)),0,1,20000),1e-8),"integral");ok(z<prev,"monotone samples");prev=z;
}
for(const e of [.01,.001,.0001,.00001]){const z=I(-4+e);ok(Math.abs(z-Math.PI/Math.sqrt(e)+1)<Math.sqrt(e),"finite part");ok(Math.abs((z+1)**2*e-Math.PI**2)<3*e,"inverse scale");}
for(const a of [1e3,1e4,1e5,1e6])ok(Math.abs(a*I(a)/Math.log(a)-2)<.01,"large parameter");
return checks;
})();
console.log(count+' finite checks passed');
