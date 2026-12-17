"use strict";
const count=(()=>{
// Finite independent checks, not replacements for proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=2000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
const L=Math.sqrt(5)/2+Math.asinh(2)/4,limit=1/(6*Math.sqrt(5));
for(const n of [4,8,16,32,64,128,256,512]){
 let P=0,Q=0;for(let k=0;k<n;k++){const l=k/n,r=(k+1)/n,c=(k+.5)/n;
 P+=Math.hypot(r-l,r*r-l*l);Q+=Math.hypot(1,2*c)/n;}
 ok(close(P,Q),"exact midpoint chord");
 ok(L>P,"positive loss");
 ok(Math.abs(n*n*(L-P)-limit)<.1/(n*n),"arc length asymptotic");
}
for(const l of [-1,-.9,-.5,0,.5,.9,1])for(const r of [-1,-.9,-.5,0,.5,.9,1]){
 if(l*r===-1)continue;
 const c=Math.abs(l)===1?l:Math.abs(r)===1?r:0;
 const d=.02,A=(1+d)*l-d*c,B=(1+d)*r-d*c;
 ok(Math.abs(A)<=1&&Math.abs(B)<=1,"construct range");
 const f=t=>t<=0?A+(c-A)*Math.exp(t/d):B+(c-B)*Math.exp(-t/d);
 const L0=simpson(t=>Math.exp(t)*f(t),-30,0,60000);
 const R0=simpson(t=>Math.exp(-t)*f(t),0,30,60000);
 ok(close(L0,l,1e-8)&&close(R0,r,1e-8),"weighted averages");
 const u=-(l+r)/2,v=(l-r)/2;
 ok(close(Math.abs(u)+Math.abs(v),Math.max(Math.abs(l),Math.abs(r))),"diamond");
}
for(const m of [1.01,1.1,1.5,2,3,10,100])for(const k of [10,100,1000]){
 const d=Math.min(.1/m,(1-1/m)/4)/k;
 const b=2*m/(1+Math.sqrt(1-2*m*d/3)),w=1/b-d/2;
 ok(w>0&&w+d<1,"moment support");
 const M=j=>b**j*(w+d/(j+1));
 ok(close(M(1),1)&&close(M(2),m),"exact moments");
 ok(M(3)>m*m&&M(3)-m*m<m**3*d,"sharp moment approach");
 const f=t=>b*(1-t/d);
 for(const j of [1,2,3])ok(close(M(j),b**j*w+simpson(t=>f(t)**j,0,d,200),1e-9),"piecewise moment quadrature");
}
return checks;
})();
console.log(count+' finite checks passed');
