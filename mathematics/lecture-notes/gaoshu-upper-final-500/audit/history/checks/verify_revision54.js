"use strict";
const count=(()=>{
// Independent finite checks, not general proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=200){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
for(let k=0;k<=20;k++){
 const c=k/20,f=x=>x+.5*x*(1-x)*(x-c);
 const g=x=>{let l=0,h=1;for(let j=0;j<50;j++){let m=(l+h)/2;if(f(m)>x)h=m;else l=m;}return(l+h)/2;};
 for(const x of [0,.1,.25,.5,.75,.9,1]){ok(close(f(g(x)),x),"inverse");ok(close(Math.abs(f(x)-g(x)),Math.abs(f(x)-x)+Math.abs(g(x)-x)),"opposite sign");}
 const A=simpson(x=>Math.abs(f(x)-g(x)),0,c)+simpson(x=>Math.abs(f(x)-g(x)),c,1);
 const B=simpson(x=>x*(1-x)*Math.abs(x-c),0,c)+simpson(x=>x*(1-x)*Math.abs(x-c),c,1);
 ok(close(A,B,1e-8),"area reflection");ok(B>=1/32-1e-12&&B<=1/12+1e-12,"area extremes");
 if(k===0||k===20)ok(close(B,1/12),"max");
 if(k===10)ok(close(B,1/32),"min");
}
const F=Math.atan,f=x=>1/(1+x*x),H=x=>x*Math.atan(x)-.5*Math.log1p(x*x);
for(const T of [.2,1,2,10,50,100])for(const x of [-100,-10,-1,0,.5,10,100]){
 const G=z=>F(z)-(H(z+T)-H(z))/T;
 const g=z=>f(z)-(F(z+T)-F(z))/T;
 const diff=(G(x+1e-4)-G(x-1e-4))/(2e-4);
 ok(close(diff,g(x),1e-6),"smooth window derivative");ok(Math.abs(G(x))<=T/2+1e-10,"bounded primitive");ok(Math.abs(g(x)-f(x))<=Math.PI/T+1e-12,"uniform average");
}
// Exact primitive increments for the nonsmooth continuous counterexample.
const F0=x=>Math.sign(x)*Math.log1p(Math.abs(x));
for(const T of [1,10,100,1000])for(const x of [-2*T,-T,-T/2,0,T,2*T]){
 ok(Math.abs(F0(x+T)-F0(x))<=2*Math.log1p(T)+1e-12,"counterexample uniform bound");
}
function integrate(q,a,T,n=2000){const dt=T/n;let y=a;for(let i=0;i<n;i++){const x=i*dt,k1=q(x)-y*y,k2=q(x+dt/2)-(y+dt*k1/2)**2,k3=q(x+dt/2)-(y+dt*k2/2)**2,k4=q(x+dt)-(y+dt*k3)**2;y+=dt*(k1+2*k2+2*k3+k4)/6;}return y;}
for(const [m,M] of [[.5,1],[1,2],[1,1],[.2,2]]){
 const T=2*Math.PI,q=x=>m*m+(M*M-m*m)*(1+Math.cos(x))/2;
 const P=a=>integrate(q,a,T);
 ok(P(m)>=m-1e-10&&P(M)<=M+1e-10,"time map");
 let l=m,h=M;for(let i=0;i<45;i++){const c=(l+h)/2;if(P(c)>c)l=c;else h=c;}const p=(l+h)/2;
 ok(close(P(p),p,1e-9),"periodic fixed point");
 for(const a of [.1,m,(m+M)/2,M,2*M])for(const t of [.1,1,3,6]){
 const y=integrate(q,a,t),z=integrate(q,p,t);
 ok(y>=Math.min(a,m)-1e-9&&y<=Math.max(a,M)+1e-9,"invariant interval");
 ok(Math.abs(y-z)<=Math.abs(a-p)*Math.exp(-m*t)+1e-8,"attraction");
 }
}
return checks;
})();
console.log(count+' finite checks passed');
