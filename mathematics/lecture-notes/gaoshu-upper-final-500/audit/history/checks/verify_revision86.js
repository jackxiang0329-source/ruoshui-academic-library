"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l);
function simp(fn,l,r,N=2000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(let k=0;k<=20;k++){let x=k/20,g=t=>.7-.4*t;for(let i=0;i<40;i++)x=g(x);near(x,.5,1e-12,"PD003 contraction example");ok((1-(1-k/20))===k/20||Math.abs(1-(1-k/20)-k/20)<1e-15,"PD003 involution")}
for(let n of [100,1000,10000]){let a=k=>1/k+k**(-1.5);near(n*n*(a(n)-a(n+1)),1,.16,"PD010 difference");near(n*n*(a(n)-1/n),Math.sqrt(n),1e-10,"PD010 correction")}
for(let k=1;k<=30;k++){let u=k/100;near(Math.cbrt(u)**3,u,1e-12,"PD016 local image example");near(Math.sin(1/(1/(k*Math.PI))),0,1e-12,"PD019 zero sequence symbolic numeric");near(Math.sin(2*k*Math.PI+Math.PI/2),1,1e-12,"PD019 nonzero");let h=Math.exp(-2*k*Math.PI),v=Math.exp(-(2*k+1)*Math.PI);near(2*Math.sin(Math.log(h))+Math.cos(Math.log(h)),1,1e-12,"PD025 first subsequence");near(2*Math.sin(Math.log(v))+Math.cos(Math.log(v)),-1,1e-12,"PD025 second subsequence")}
const d=x=>x===0?0:Math.abs(x)*(2*Math.sin(Math.log(Math.abs(x)))+Math.cos(Math.log(Math.abs(x))));
for(let i=-30;i<=30;i++)for(let j=i+1;j<=30;j++){let a=i/30,b=j/30;ok(Math.abs(d(a)-d(b))<=4*(b-a)+1e-12,"PD025 Lipschitz sample");let D=x=>x>=0?6*x:12*x;ok(Math.abs(D(a)-D(b))<=12*(b-a)+1e-12,"PD036 Lipschitz sample");let F=x=>x>=0?x**3:2*x**3;ok(F(a)<F(b),"PD036 monotonic sample")}
for(let x of [-2,-1,-.1,.1,1,2]){let y=x+x*Math.abs(x),g=Math.sign(y)*(Math.sqrt(1+4*Math.abs(y))-1)/2;near(g,x,1e-12,"PD021 inverse");near((2*Math.abs(x))/x,2*Math.sign(x),1e-12,"PD021 derivative jump");near((28/9)*Math.cbrt(x)/x,(28/9)*Math.abs(x)**(-2/3),1e-12,"PD028 third quotient")}
for(let i=1;i<30;i++)for(let j=i+1;j<=30;j++){let u=i/10,v=j/10;ok((Math.exp(v)*(1-v))<(Math.exp(u)*(1-u)),"PD039 example");ok((2*v+v**3)-(2*u+u**3)>=2*(v-u),"PD040 example");ok(Math.exp(v)>=Math.exp(u)+Math.exp(u)*(v-u)+(v-u)**2/2,"PD053 example")}
for(let n of [1,10,100]){let x=(2*n*Math.PI)**(-.5),y=((2*n+1)*Math.PI)**(-.5);near(1+2*x*Math.sin(1/x**2)-2*Math.cos(1/x**2)/x,1-2/x,1e-11,"PD056 negative");near(1+2*y*Math.sin(1/y**2)-2*Math.cos(1/y**2)/y,1+2/y,1e-11,"PD056 positive")}
for(let x of [-20,-3,.2,2,10]){let F=x=>2*x+1-Math.cos(x);near(F(x+2*Math.PI)-F(x),4*Math.PI,1e-12,"PD069 drift")}
for(let x of [2,4,8,16])ok(x/(2*x*x)<=1/(x/2)-1/x,"PD071 tail comparison");
near(simp(x=>x*x,0,1),1/3,1e-12,"PD077 positive integral example");near(simp(x=>Math.abs(x),-1,1),1,1e-12,"PD082 changing sign example");
near(simp(x=>Math.cos(x)**2,0,2*Math.PI),Math.PI,1e-12,"PD095 incompatibility");
for(let x of [-3,0,.5,1,2]){let y=(Math.sin(x)-Math.cos(x))/2,yp=(Math.cos(x)+Math.sin(x))/2;near(y+yp,Math.sin(x),1e-12,"PD100 periodic example");near((Math.sin(x+2*Math.PI)-Math.cos(x+2*Math.PI))/2,y,1e-12,"PD100 shift")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
