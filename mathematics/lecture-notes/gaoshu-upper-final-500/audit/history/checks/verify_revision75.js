"use strict";
function runTests(){
let checks=0;function ok(v,l){if(!v)throw Error(l);checks++}function near(a,b,tol,l){ok(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),l+": "+a+" vs "+b)}
function mul(a,b){let c=Array(5).fill(0);for(let i=0;i<5;i++)for(let j=0;j+i<5;j++)c[i+j]+=a[i]*b[j];return c}
for(const a of [-2,-.5,0,1,3])for(const b of [-1,0,2])for(const c of [-2,.25,1]){let z=[0,1,0,0,0];for(let n=1;n<=10;n++){let z2=mul(z,z),z3=mul(z2,z),z4=mul(z3,z);z=z.map((x,i)=>x+a*z2[i]+b*z3[i]+c*z4[i]);near(z[2],n*a,1e-12,"second coefficient");near(z[3],n*b+n*(n-1)*a*a,1e-12,"third coefficient");near(z[4],n*c+2.5*n*(n-1)*a*b+.5*n*(n-1)*(2*n-3)*a**3,1e-12,"fourth coefficient")}}
function simp(f,l,r,n=2000){let h=(r-l)/n,s=f(l)+f(r);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(l+i*h);return s*h/3}
// convergent oscillatory tail: integrate remainder by parts, then bound omitted distant tail
for(const p of [1.1,1.5,2,3,5])for(const L of [2,5,10,30,100]){let q=p+4,R=L+400*Math.PI,v=0;for(let k=0;k<400;k++){let a=L+k*Math.PI;v+=simp(u=>(L/u)**q*Math.sin(u),a,a+Math.PI,100)}let S4=L**(-q)*v;let S2=L**(-p-2)*Math.cos(L)+(p+2)*L**(-p-3)*Math.sin(L)-(p+2)*(p+3)*S4;let S=L**(-p)*Math.cos(L)+p*L**(-p-1)*Math.sin(L)-p*(p+1)*S2;let bound=2*p*(p+1)*L**(-p-2);ok(Math.abs(S-L**(-p)*Math.cos(L)-p*L**(-p-1)*Math.sin(L))<=bound+1e-14,"two-term remainder");near(L**p*S,Math.cos(L)+p/L*Math.sin(L),2*p*(p+1)/L**2+1e-10,"scaled tail");ok(R>L,"positive truncation")}
for(const e1 of [.2,1,2,5,10,25]){let b=[e1];for(let k=0;k<65;k++)b.push(2*b[k]/(Math.sqrt(9+2*b[k])+3));let logs=0;for(let j=1;j<b.length;j++)logs+=Math.log1p(b[j]/6);let L=e1*Math.exp(-logs),D=L*L/12,E=L**3/288;ok(L>0&&L<e1,"positive product");for(let k=0;k<25;k++){near(b[k],3*b[k+1]+b[k+1]**2/2,1e-13,"inverse relation");let sum=0;for(let j=k;j<65;j++)sum+=.5*3**j*b[j+1]**2;near(3**k*b[k]-L,sum,1e-12,"tail identity")}
for(let k=3;k<=12;k++){let q=3**(-k),sk=b[k]/q;let tail=0,third=0;for(let j=k;j<65;j++){let t=3**(-j),sj=b[j+1]/(t/3);tail+=.5*t/9*sj*sj;let sjMinus=0;for(let r=j+1;r<65;r++)sjMinus+=.5*3**r*b[r+1]**2;third+=.5*t/9*sjMinus*(sj+L)}near(tail/q,D,3*L**3*q+1e-12,"second term");near(third/q**2,E,3*L**4*q+1e-10,"third term");near(sk,L+tail,1e-12,"tail reconstruction")}}
return checks;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
