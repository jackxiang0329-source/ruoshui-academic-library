"use strict";
const count=(()=>{
// Independent finite checks; exact proofs are in the solutions.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=2000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
const c=1/(2*3**.25),K=4*c/3;
for(const d of [.1,.01,.001,.0001,.00001]){
 const H=z=>-1+4*Math.sqrt(3)*z*z+4*Math.sqrt(d)*z**3;
 const root=side=>{let lo=0,hi=2*c;for(let i=0;i<60;i++){let mid=(lo+hi)/2;if(H(side*mid)>0)hi=mid;else lo=mid;}return side*(lo+hi)/2;};
 const l=root(-1),r=root(1);
 ok(close(H(l),0)&&close(H(r),0),"scaled roots");
 ok(Math.abs(l+c)<Math.sqrt(d)&&Math.abs(r-c)<Math.sqrt(d),"root scales");
 ok(Math.abs(simpson(z=>-H(z),l,r)-K)<d,"barrier");
}
for(const T of [.1,.3,Math.PI/2,Math.PI,2,5,8]){
 const a=Math.sin(2*T)>=0?-T/2:Math.PI/4-T/2,p=x=>-Math.cos(2*x)/3;
 const K=T/18+Math.abs(Math.sin(2*T))/36;
 ok(close(simpson(x=>p(x)**2,a,a+T),K,1e-8),"window maximum");
 for(const [A,B] of [[.1,.2],[1,0],[0,1],[-2,3]]){
 const h=x=>A*Math.cos(x)+B*Math.sin(x);
 const I=simpson(x=>(p(x)+h(x))**2,a,a+T);
 const J=simpson(x=>(p(x)+h(x))**2,a+Math.PI,a+Math.PI+T);
 const E=simpson(x=>h(x)**2,a,a+T);
 ok(close((I+J)/2,K+E,1e-8),"pair identity");
 ok(Math.max(I,J)>K,"strict minimum");
 }
}
for(const b of [-2,0,1,3])for(const e of [-1,0,2])for(const t of [-.3,-.1,.1,.3]){
 const x=t**3+t**5,y=x+b*t**6+2*b*t**8+e*t**9;
 const R=-b*t**10-e*(3*t**11+3*t**13+t**15);
 ok(close(y-x-b*x*x-e*x**3,R),"exact residual");
 const z=Math.cbrt(x);
 ok(close(z,t*Math.cbrt(1+t*t)),"smooth coordinate");
 if(b===0&&e===0)ok(y===x,"identity");
}
return checks;
})();
console.log(count+' finite checks passed');
