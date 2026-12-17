"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(a,b,t,l)=>ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(b)),l+" "+a+" != "+b);
for(let b of [-4,-1,0,2,5])for(let x of [-.04,-.02,-.01,.01,.02,.04]){let t=x/(1-b*x*x),M=x*x/(1-b*x*x);ok(Math.abs(t)<1,"TK021 feasible");near(M,2*x*t+b*x*x*t*t-t*t,1e-12,"TK021 quadratic model");near((M-x*x)/x**4,b,.05,"TK021 fourth");near(t/x,1,.01,"TK021 maximizer")}
function mul(a,b,N=8){let c=Array(N).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length&&i+j<N;j++)c[i+j]+=a[i]*b[j];return c}
function comp(a,b,N=8){let v=Array(N).fill(0),z=[1];for(let i=0;i<a.length;i++){for(let j=0;j<z.length&&j<N;j++)v[j]+=a[i]*z[j];z=mul(z,b,N)}return v}
const y=[0,-1,2,-2.5,14/3],exp=[1,1,1/2,1/6,1/24],e=comp(exp,y,5);for(let k=1;k<=4;k++)near(e[k-1]+y[k],k===2?1:0,1e-12,"TK022 residual");
for(let a of [-2,0,1])for(let b of [-2,0,3])for(let c of [-1,2])for(let d of [-1,1]){let f=[0,-1,a,b,c,d],u=-2*(b+a*a),v=a*(b+a*a),w=-2*d-6*a*c+3*b*b-a*a*b,g=comp(f,f,6),z=[0,1];near(g[3],u,1e-12,"TK023 cubic");near(g[4],v,1e-12,"TK023 quartic");near(g[5],w,1e-12,"TK023 quintic");for(let n=1;n<=5;n++){z=comp(g,z,6);near(z[3],n*u,1e-12,"TK023 iterated cubic");near(z[4],n*v,1e-12,"TK023 iterated quartic");near(z[5],n*w+3*u*u*n*(n-1)/2,1e-12,"TK023 iterated quintic")}}
let eg=comp(exp,[0,-.5,1/3,-.25,1/5],5);near(2*eg[2],11/12,1e-12,"TK024 second");near(6*eg[3],-21/8,1e-12,"TK024 third");
for(let x of [-.9,-.5,0,.2,1,4]){let s=0;for(let k=0;k<1000;k++){let t=(k+.5)/1000;s+=2*t*t/(1+t*x)**3/1000}ok(s>0,"TK024 log convex")}
for(let x of [-.01,-.005,.005,.01])for(let A of [-Math.SQRT2,Math.SQRT2]){let z=A*x+2*x*x/3;ok(Math.abs(z-Math.log1p(z)-x*x)<5*x**4,"TK025 local branch")}
for(let m=2;m<=10;m++){let t=1/(m-1),h=v=>v/(1+v)**m,b=h(t),D=(m-1)**(m+2)/m**(m+1);for(let q of [.001,.0003,.0001]){let v=t*(1-q),dx=b-h(v),hp=(1-(m-1)*v)/(1+v)**(m+1),hpp=-(m-1)/(1+v)**(m+1)-(m+1)*(1-(m-1)*v)/(1+v)**(m+2);near(Math.sqrt(dx)/hp,1/Math.sqrt(2*D),.003,"TK026 first");near(dx**1.5*(-hpp)/hp**3,1/(2**1.5*Math.sqrt(D)),.004,"TK026 second")}}
for(let a of [1,2,4,4.01,4.1,5,10,20]){let H=v=>(a*v+4)/(v+a)**2,v=a<=4?2:a-8/a,M=H(v);near(M,a<=4?2/(a+2):a*a/(4*(a*a-4)),1e-12,"TK027 peak");for(let i=0;i<=100;i++)ok(H(2+i*.3)<=M+1e-12,"TK027 global sample");if(a>4)near(M-H(2),(a-4)**2/(4*(a*a-4)),1e-12,"TK027 height")}
for(let x of [.005,.01,.02,.05]){let v=2*Math.cosh(x),d=(v-2)**2/(3*(v+4)**2);near(d/x**4,1/108,.0001,"TK027 flat peak")}
for(let h of [.001,.005,.01]){let a=4+h;near(2*Math.acosh((a-8/a)/2)/Math.sqrt(h),Math.sqrt(6),.005,"TK027 spacing");near(1/(4*(a*a-4)),1/48,.0002,"TK027 height limit")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
