"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function simp(fn,l,r,N=4000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(const n of [100,500,2000]){let log=0,l=0;for(let k=1;k<=n;k++){log+=Math.log1p(k/n**2);l+=Math.log(k)}near(n*Math.expm1(log-.5)*Math.sqrt(Math.E),Math.sqrt(Math.E)/3,.01,"TK011");ok(l/n-Math.log(n)>=-1+1/n-1e-12&&l/n-Math.log(n)<=-1+(1+Math.log(n))/n+1e-12,"TK019")}
for(const x of [.001,.005,.01,-.001,-.005,-.01]){let y=-x+2*x*x-2.5*x**3;ok(Math.abs(x*Math.exp(y)+y-x*x)<=10*x**4,"TK022");let z=x*x-x**3+.5*x**4;ok(Math.abs(Math.exp(z)+x*z-1-x*x)<=10*Math.abs(x)**5,"TK035");let v=Math.exp(Math.log1p(x)/x);ok(Math.abs(v-Math.E*(1-x/2+11*x*x/24))<=2*Math.abs(x)**3,"TK024");ok(Math.abs(Math.log1p(x)-Math.sin(x)+x*x/2-x**3/2+x**4/4)<=2*Math.abs(x)**5,"TK039")}
for(let k=0;k<=4;k++){let pow=x=>k===0?1:x**k;near(pow(2)+pow(-2)-4*pow(1)-4*pow(-1)+6*pow(0),k===4?24:0,1e-12,"TK034")}
for(let i=1;i<=100;i++){let x=i/20;let F=Math.log1p(x)-2*x/(2+x),G=(x/(1+x))**3;ok(F>=G/12-1e-14,"TK036");for(let a of [-4,-3,-2,0,.5,1,2]){let s=(1-a)*x*x-(3+a),d=2*x*s/(1+x*x)**3;let h=1e-4,fp=z=>(1-z*z)/(1+z*z)**2+a/(1+z*z);near((fp(x+h)-fp(x-h))/(2*h),d,1e-6,"TK038 derivative");if(a<=-3)ok(d>0,"convex");else if(a>=1)ok(d<0,"concave");else ok(d*(x-Math.sqrt((3+a)/(1-a)))>=-1e-13,"inflection")}
ok(6*x*x-3*x**3<=32/9+1e-12,"TK049");near(simp(t=>(1-t)*Math.exp(x*t),0,1), (Math.expm1(x)-x)/(x*x),1e-10,"TK048");}
let a=Math.E**2/(Math.E**2-1),f=x=>x*x*(Math.log(x)-a),t=Math.exp(a-.5);near(f(1),f(Math.E),1e-12,"TK046 equal endpoints");near(f(t),-.5*Math.exp(2*a-1),1e-12,"TK046 min");
function F52(x){return Math.log((x*x-Math.SQRT2*x+1)/(x*x+Math.SQRT2*x+1))/(4*Math.SQRT2)+(Math.atan(Math.SQRT2*x-1)+Math.atan(Math.SQRT2*x+1))/(2*Math.SQRT2)}
for(let x of [-5,-2,-1,0,.5,1,2,5])near(F52(x)-F52(0),simp(t=>t*t/(1+t**4),0,x),1e-10,"TK052");
near(simp(x=>Math.log1p(x)/(1+x*x),0,1),Math.PI*Math.log(2)/8,1e-12,"TK072");
for(let n of [10,20,50,100]){let val=n*simp(x=>x**n/(1+x**n),0,1);ok(val<=Math.log(2)+1e-10&&val>=Math.log(2)-1/(n+1)-1e-10,"TK074")}
near(2*simp(r=>r*(.75+r-r*r),0,1.5),45/32,1e-12,"TK082");
let r=(Math.sqrt(5)-1)/2,t0=1/Math.sqrt(2),P=x=>x**5/5-x**3/3+x/4,Q=x=>x**3/3-x*x/2+x/4;let v=P(r)-Q(r)-Q(.5)+Q(1)-P(1)+P(t0);
near(v,109/120-5*Math.sqrt(5)/12+Math.sqrt(2)/15,1e-12,"TK088");near(v,simp(x=>{let A=.5-x*x,B=x-.5;return x<=.5?A*A-B*B:x<=t0?Math.max(A*A,B*B):B*B-A*A},0,1),1e-8,"TK088 section");
for(let x of [0,.5,1,2,5]){let y=(2-x/2)*Math.exp(-x),d=(x/2-2.5)*Math.exp(-x),dd=(3-x/2)*Math.exp(-x);near(dd-y,Math.exp(-x),1e-12,"TK095");let u=(x*x+x)/2,up=x+.5;near(Math.exp(x)*(u+2*up+1)-2*Math.exp(x)*(u+up)+Math.exp(x)*u,Math.exp(x),1e-11,"TK100")}
for(let i=0;i<10;i++)for(let j=i+1;j<=10;j++)for(let k=0;k<10;k++)for(let l=k+1;l<=10;l++){let a=i/10,b=j/10,c=k/10,d=l/10,h=(s,t)=>1/(1+s*t);ok(h(a,c)+h(b,d)-h(a,d)-h(b,c)<0,"TK005 elementary exchange")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
