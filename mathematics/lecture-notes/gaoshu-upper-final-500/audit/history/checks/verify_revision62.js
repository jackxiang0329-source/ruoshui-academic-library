"use strict";
const count=(()=>{
// Finite independent checks; not substitutes for the proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-9){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=4000){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
const A=x=>simpson(u=>u*(1+x)**2/(1+u*x)**2,0,1),B=x=>simpson(u=>u*u*(1+x)**3/(1+u*x)**3,0,1);
let pa=.5,pb=1/3;
for(const x of [.01,.05,.1,.3,1,2,5,10,20]){
 const aa=A(x),bb=B(x),aa2=(1+x)**2*(Math.log1p(x)-x/(1+x))/x**2,bb2=(1+x)**3*(Math.log1p(x)+2/(1+x)-1/(2*(1+x)**2)-1.5)/x**3;
 ok(aa>pa&&bb>pb&&bb<aa,"kernel order");ok(close(aa,aa2,1e-7)&&close(bb,bb2,1e-7),"closed kernels");pa=aa;pb=bb;
 for(const a of [.2,.4,.6,1.2]){
  const L=x=>Math.log1p(x)/x-a/(1+x),h=1e-4;
  ok(close((L(x+h)-L(x-h))/(2*h),(a-aa)/(1+x)**2,1e-6),"log derivative");
  ok(close((L(x+h)-2*L(x)+L(x-h))/h**2,2*(bb-a)/(1+x)**3,2e-6),"log curvature");
 }
}
function root(f,a){let l=0,r=30;ok(f(r)>a,"bracket");for(let i=0;i<40;i++){let m=(l+r)/2;if(f(m)<a)l=m;else r=m;}return(l+r)/2;}
for(const a of [.51,.6,.8,1,1.3]){const s=root(A,a),t=root(B,a);ok(s<t&&close(A(s),a,1e-8)&&close(B(t),a,1e-8),"critical order");}
// Smooth nonnegative functions with higher-order zeros, and exact local quadratic bounds.
for(const k of [2,3,4,5])for(const z of [-1,0,2])for(const h of [-.2,-.05,.05,.2]){
 const x=z+h,f=h**(2*k),fp=2*k*h**(2*k-1),M=2*k*(2*k-1)*(2*Math.abs(h))**(2*k-2);
 ok(fp*fp<=2*M*f,"local derivative bound");
 ok(close(fp/(2*Math.sqrt(f)),k*Math.sign(h)*Math.abs(h)**(k-1)),"square-root derivative");
}
// A function with zeros accumulating at zero: f=x^8 sin^4(1/x), sqrt(f)=x^4 sin^2(1/x).
for(const n of [10,20,50,100,200])for(const theta of [.2,.7,1.2,2]){
 const x=1/(n*Math.PI+theta),s=Math.sin(1/x),c=Math.cos(1/x);
 const gp=4*x**3*s*s-2*x*x*s*c;
 ok(Math.abs(gp)<=4*x**3+2*x*x,"accumulation bound");
}
const W=(f,a)=>2*Math.PI*simpson(x=>(a-x)*f(x),0,a);
const E=(f,a)=>2*Math.PI*simpson(r=>r*Math.max(0,f(a+r)-f(a-r)),0,1-a);
for(const f of [x=>1,x=>1-(x-.5)**2,x=>Math.exp(-4*(x-.5)**2),x=>1+3*(x-.5)**2]){
 for(const a of [.51,.6,.7,.8,.9,.99]){
 const V=W(f,a)+E(f,a),Vdirect=2*Math.PI*(simpson(r=>r*Math.max(f(a-r),f(a+r)),0,1-a)+simpson(r=>r*f(a-r),1-a,a));
 ok(close(V,Vdirect,1e-8),"union shells");
 ok(E(f,a)>=-1e-12&&E(f,a)<=Math.PI*Math.max(f(0),f(.5))*(1-a)**2+1e-10,"defect bound");
 const h=1e-4;ok(close((W(f,a+h)-2*W(f,a)+W(f,a-h))/h**2,2*Math.PI*f(a),1e-5),"volume curvature");
 if(f(1)<=f(.5))ok(close(E(f,a),0),"monotone defect");else ok(E(f,a)>0,"nonmonotone defect");
 }
}
return checks;
})();
console.log(count+' finite checks passed');
