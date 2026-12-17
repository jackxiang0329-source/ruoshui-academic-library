"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function simp(fn,l,r,N=20000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(const x of [.05,.08,-.05,-.08]){near((Math.log(Math.cos(x))+x*x/2+x**4/12)/x**6,-1/45,.001,"JS001");near((Math.log1p(x+x*x/2)-x+x**3/6)/x**4,1/8,.025,"JS002");near((Math.log1p(2*x/(1-x))-2*Math.atan(x)-4*x**3/3)/x**7,4/7,.003,"JS011");near((Math.exp(Math.atan(x)*Math.log1p(x*x))-1)/x**3,1,.015,"JS018");near((Math.exp(x+x*x)-1-x-1.5*x*x-7*x**3/6)/x**4,25/24,.12,"JS023")}
for(let x of [.005,.01,.02,-.005,-.01,-.02])near((Math.exp(Math.log(Math.log1p(x)/x)/x)-Math.exp(-.5)*(1+5*x/24))/x**2,-119*Math.exp(-.5)/1152,.002,"JS004 small x");
for(const init of [.1,.5,.9]){let a=init;for(let n=1;n<20000;n++){let b=a/(1+a*a);if(n<=100)near(1/(b*b)-1/(a*a),2+a*a,1e-10,"JS007");a=b}near(Math.sqrt(20000)*a,1/Math.sqrt(2),.005,"JS007 rate")}
for(let n of [100,101,1000,1001,10000,10001]){let s=0;for(let k=1;k<=n;k++)s+=(-1)**k*Math.log1p(k/n);near(s,(n%2?-1:1)*Math.log(2)/2,.004,"JS008")}
for(let x of [10,100,1000]){let s=1/x,A=Math.sqrt(1+s+s*s),B=Math.sqrt(1-s+s*s);near(x*x*(2/(A+B)-1),-3/8,.005,"JS016")}
for(let t of [.001,.003,.01]){let x=t-Math.log1p(t);near((t*t-2*x)/x**1.5,4*Math.SQRT2/3,.03,"JS020")}
for(let u of [-3,-1,-.2,0,.2,1,3]){let G2=v=>2*v*(1+v*v)/(2+v*v)**3,h=1e-5;near((G2(u+h)-G2(u-h))/(2*h)*(1+u*u)/(2+u*u),2*(1+u*u)*(1-u*u)*(3*u*u+2)/(2+u*u)**5,1e-9,"JS025")}
for(let x of [.01,.03,.05,-.01,-.03])near(Math.abs(Math.sin(x)-x*Math.cos(x))/Math.abs(x)**3,1/3,.001,"JS030");
for(let n=0;n<=8;n++)for(let x of [.1,.3,.5,1]){let r=simp(t=>t**(2*n+2)/(1+t*t),0,x,2000),top=x**(2*n+3)/(2*n+3);ok(r<=top+1e-12&&r>=top/(1+x*x)-1e-12,"JS031")}
function checkJS033(){
let checks=0;
for(let a of [.1,.5,1,2,4])for(let ratio of [1.01,1.1,1.5,2,5]){let b=a*ratio,G=Math.sqrt(a*b),L=(b-a)/Math.log(b/a),A=(a+b)/2;if(!(a<G&&G<L&&L<A&&A<b))throw Error("JS033 order");checks++}
for(let t of [.001,.002,.005,.01,.02]){let v=(Math.sinh(t)/t-1)/(Math.cosh(t)-1);if(Math.abs(v-1/3)>t*t/10+1e-8)throw Error("JS033 local ratio");checks++}
return checks;
}
count+=checkJS033();
for(let i=-100;i<=100;i++)for(let a of [-1,0,1,4,8]){let t=(i/10)**2;ok(1+a*(1-t)/(1+t)**2>=-1e-12,"JS034")}
for(let k of [.1,.5,1,2,3,5]){let r=Math.max(1,(2/k)**(1/3)),S=t=>k*t*t+4/t;for(let i=0;i<100;i++)ok(S(r)<=S(1+i/10)+1e-12,"JS041")}
for(let k of [1,1.5,2,4,10])for(let j=0;j<100;j++){let t=k+j/10;ok((t+1)/Math.sqrt(1+t*t)<=(k+1)/Math.sqrt(1+k*k)+1e-12,"JS043")}
for(let x of [-3,-.7,.3,2,4])near(1/x-.75/(x-1)+.5/(x-1)**2-.25/(x+1),1/(x*(x-1)**2*(x+1)),1e-12,"JS050");
for(let x of [-3,-1,0,1,3]){near(1/(9*(x*x+1))-11/(72*(x*x+4))-(4-x*x)/(24*(x*x+4)**2),1/((x*x+1)*(x*x+4)**2),1e-12,"JS052");let t=x+1;near(1.5/(1+t*t)+(1+t*t-2*t*(t+2))/(2*(1+t*t)**2),(x*x+1)/(x*x+2*x+2)**2,1e-12,"JS063")}
for(let x of [-1.5,-.5,0,.5,1.5])near(Math.sqrt(5)*Math.atan(Math.sqrt(5)*x/Math.sqrt(4-x*x))-Math.asin(x/2),simp(v=>Math.sqrt(4-v*v)/(1+v*v),0,x),1e-10,"JS056");
for(let m=0;m<=5;m++)for(let b of [.5,1,2]){let fac=1;for(let j=1;j<=m;j++)fac*=j;near(simp(t=>t**m*Math.exp(-b*t),0,100/b),fac/b**(m+1),1e-7,"JS067")}
near(.5-2*simp(t=>(t*t-.5)**2,1/Math.sqrt(2),1),(4+2*Math.SQRT2)/15,1e-12,"JS082");near(simp(y=>y*y*(4-y),0,4),64/3,1e-12,"JS088");
for(let x of [.62,.8,1,2,5]){let s=Math.sqrt(1+2*Math.log(x)),y=x*(1-s),d=1-s-1/s;near(d,y/x+1/(y/x-1),1e-12,"JS091");ok(d<=-1+1e-12,"JS091 sign")}
for(let x of [.1,.5,1,2,10]){let t=Math.log(x),y=t-Math.sin(t),d=(1-Math.cos(t))/x,dd=(Math.sin(t)-1+Math.cos(t))/(x*x);near(x*x*dd+x*d+y,t,1e-12,"JS100");ok(d>=0,"JS100 sign")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
