"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function simp(f,l,r,n=4000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
const Q=u=>2*u-u*u,l=x=>Math.max(0,4*x-1),h=x=>Math.min(4*x,1);
near(2*simp(x=>Q(l(x)),0,.5),1/3,1e-12,"lower envelope");near(2*simp(x=>Q(h(x)),0,.5),5/6,1e-12,"upper envelope");
for(const e of [.2,.1,.05,.01,.001]){let a=.25-e,b=.25+e,F=x=>x<=a?0:x<=b?(x-a)**2/e:4*(x-.25);near(F(.5),1,1e-12,"center value");for(let k=0;k<=50;k++){let x=k/100;ok(F(x)>=l(x)-1e-12&&F(x)<=h(x)+1e-12,"envelope order");ok(Math.abs(F(x)-l(x))<=8*e,"uniform error")}let I=2*simp(x=>Q(F(x)),0,.5),J=2*simp(x=>Q(4*x-F(x)),0,.5);ok(I>1/3&&J<5/6,"strict values");ok(I-1/3<=16*e&&5/6-J<=16*e,"sharp approximation")}
for(let m=1;m<=6;m++){let B=t=>(t*(.5-t))**(m+1),d=t=>(m+1)*(t*(.5-t))**m*(.5-2*t);near(B(0),0,1e-14,"endpoint B");near(B(.5),0,1e-14,"endpoint B");near(d(0),0,1e-14,"endpoint slope");near(d(.5),0,1e-14,"endpoint slope");for(let k=1;k<50;k++){let t=k/100;ok(Math.sign(d(t))===Math.sign(.25-t),"finite zeros");let F=x=>x<.5?B(x):B(x-.5),G=x=>x<.5?B(x):-B(x-.5);let fp=x=>x<.5?d(x):d(x-.5),gp=x=>x<.5?d(x):-d(x-.5);near(Math.hypot(1,fp(t+.5)),Math.hypot(1,gp(t+.5)),1e-14,"arc density");ok(F(t)>0&&F(t+.5)>0&&G(t)>0&&G(t+.5)<0,"not global sign")}}
function poly(m,r,deriv=false){let re=0,im=0,a=1;for(let j=0;j<m;j++){let k=m-1-j,phase=(j-1)*Math.PI/2;if(!deriv||k>0){let term=a*(deriv?k*r**(k-1):r**k);re+=term*Math.cos(phase);im+=term*Math.sin(phase)}a*=k}return [re,im]}
function rot(z,s){return [z[0]*Math.cos(s)-z[1]*Math.sin(s),z[0]*Math.sin(s)+z[1]*Math.cos(s)]}
for(let m=2;m<=6;m++)for(const r of [1,1.2,2,3,5]){let p=poly(m,r),d=poly(m,r,true);near(d[0]-p[1],r**(m-1),1e-10,"polynomial derivative real");near(d[1]+p[0],0,1e-9,"polynomial derivative imag");let a=rot(p,r),b=rot(poly(m,1),1);near(m*(a[0]-b[0]),simp(s=>m*s**(m-1)*Math.cos(s),1,r),1e-9,"resonant integral real");near(m*(a[1]-b[1]),simp(s=>m*s**(m-1)*Math.sin(s),1,r),1e-9,"resonant integral imag")}
for(const m of [2,3,4,5])for(const x of [1,3,10,30,100]){let r=(1+x)**(1/m),a=rot(poly(m,r),r),b=rot(poly(m,1),1),bc=simp(t=>Math.cos(4*t+(1+t)**(1/m)),0,x,16000),bs=-simp(t=>Math.sin(4*t+(1+t)**(1/m)),0,x,16000);ok(Math.hypot(bc,bs)<=.5+1/16,"nonresonant bound");let z=rot([(m*(a[0]-b[0])+bc)/4,(m*(a[1]-b[1])+bs)/4],2*x);near(z[1],simp(t=>.5*Math.sin(2*(x-t))*Math.cos(2*t+(1+t)**(1/m)),0,x,16000),2e-7,"solution convolution");near(z[0],simp(t=>.5*Math.cos(2*(x-t))*Math.cos(2*t+(1+t)**(1/m)),0,x,16000),2e-7,"derivative convolution")}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
