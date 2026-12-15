"use strict";
const count=(()=>{
// Finite independent checks, not substitutes for the proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=2000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
const alpha=Math.SQRT2/4,frac=x=>x-Math.floor(x),phi=t=>t*(1-t)+frac(2*t)*(1-frac(2*t));
const f=x=>Math.abs(x-alpha)+Math.abs(x-2*alpha),exact=[alpha,2*alpha].reduce((s,b)=>s+(b*b+(1-b)**2)/2,0);
let min=Infinity,max=-Infinity;
for(let n=1;n<=500;n++){
 let T=(f(0)+f(1))/2;for(let k=1;k<n;k++)T+=f(k/n);
 const e=n*n*(T/n-exact),z=phi(frac(n*alpha));
 ok(close(e,z,1e-8),"trapezoidal defect");ok(z>=0&&z<=.45+1e-12,"cluster bound");
 min=Math.min(min,z);max=Math.max(max,z);
}
ok(min<.01&&max>.4499,"sample near extrema");
for(const q of [-1,0,.5,.75,1,1.5,2,3])for(const p of [-2,-.5,.2,1,5]){
 const exact=q===1?.5*Math.log1p(p*p):Math.expm1((1-q)*Math.log1p(p*p))/(2*(1-q));
 ok(close(simpson(u=>u*(1+u*u)**(-q),0,p),exact,1e-8),"velocity displacement");
}
for(const q of [1.25,1.5,2,3])for(const p of [10,30,100]){
 // Stable tail integral t=p/u, normalized by p^(1-2q).
 const tail=simpson(u=>u===0?0:u**(2*q-2)*(1+(u/p)**2)**(-q),0,1,20000);
 const Ynorm=(1+1/(p*p))**(1-q)/(2*q-2);
 const beta=(2*q-2)/(2*q-1),ratio=Ynorm/tail**beta,target=(2*q-1)**beta/(2*q-2);
 ok(Math.abs(ratio/target-1)<.1,"endpoint ratio");
}
for(const a of [.5,1,2])for(const b of [.5,1,3])for(const c of [-3,-.25,0,.25,3]){
 const S=a+b,I=Math.PI*S/(a*b*(c*c+S*S)),J=I/(2*a)*(1/a-1/S+2*S/(c*c+S*S));
 // x=tan(t): integrands extend by zero at the two endpoints.
 const g=(t,p)=>{if(Math.abs(Math.abs(t)-Math.PI/2)<1e-14)return 0;const x=Math.tan(t);return (1+x*x)/((x*x+a*a)**p*((x-c)**2+b*b));};
 ok(close(simpson(t=>g(t,1),-Math.PI/2,Math.PI/2,12000),I,1e-8),"kernel integral");
 ok(close(simpson(t=>g(t,2),-Math.PI/2,Math.PI/2,12000),J,1e-8),"squared kernel");
 if(c!==0){const M=(c*c+(a+b)**2)*(c*c+(a-b)**2),A=2*c/M,B=(c*c+b*b-a*a)/M,D=(c*c+a*a-b*b)/M;
 for(const x of [-2,-.3,0,.8,2])ok(close((A*x+B)*((x-c)**2+b*b)+(-A*(x-c)+D)*(x*x+a*a),1,1e-9),"partial fractions");}
}
return checks;
})();
console.log(count+' finite checks passed');
