"use strict";
function runTests(){
let count=0;const ok=(v,l)=>{if(!v)throw Error(l);count++};const near=(x,y,t,l)=>ok(Math.abs(x-y)<=t*Math.max(1,Math.abs(y)),l+" "+x+" != "+y);
function simp(fn,l,r,N=4000){let h=(r-l)/N,s=fn(l)+fn(r);for(let i=1;i<N;i++)s+=(i%2?4:2)*fn(l+i*h);return s*h/3}
for(let x of [.01,.02,.03,-.01,-.02]){let t=Math.sin(x)**2;near(Math.expm1(.5+Math.log1p(-t)/(2*t))/x**2,-.25,.001,"XZ006");let a=.25,b=1/24,c=-.25;ok(Math.abs((1+a*x+b*x*x)/(1+c*x)-Math.expm1(x)/x)<Math.abs(x)**4,"XZ019");let T=2*x/(1+Math.sqrt(1+4*x));ok(Math.abs(Math.exp(2*T)-(1+2*x+4*x**3/3))<10*x**4,"XZ024");let g=x-x*x+x**3;ok(Math.abs(g+g*g+g**3-x)<10*x**4,"XZ026");let s=x/2+x**3/96+x**5/1920;ok(Math.abs(s+Math.sin(s)-x)<Math.abs(x)**7+1e-16,"XZ029")}
for(let n of [100,500,2000]){let S=0;for(let k=1;k<=n;k++)S+=1/(n+k);near(n*(S-Math.log(2)),-.25,.002,"XZ014")}
for(let k=1;k<=50;k++){let x=1/(2*k*Math.PI+Math.PI/2);near(12*x*x*Math.sin(1/x)-6*x*Math.cos(1/x)-Math.sin(1/x),12*x*x-1,1e-12,"XZ025");let r=1+Math.SQRT2,g=x=>x+1/x-2*Math.log(x);ok(g(k/5)>=g(r)-1e-12,"XZ039");for(let a of [-1,0,1,2])ok(x*x+2*a*x+1>=-1e-12,"XZ041")}
for(let b of [-2,0,1,3]){let x=Math.exp(b-1);near(x*Math.log(x)-b*x,-x,1e-12,"XZ043")}
for(let j=1;j<=100;j++){let x=j/20;ok(Math.exp(x)/x>=Math.E-1e-12,"XZ044");let B=Math.log1p(x*x)-2*x*x/(1+x*x);ok(B>=Math.log(2)-1-1e-12,"XZ050");let H=(x-2)*Math.exp(-x);ok(H<=Math.exp(-3)+1e-12,"XZ053");ok(4*x*(x-1)>=-1-1e-12,"XZ049")}
for(let a of [-.02,-.01,-.001]){let H=x=>(x-2)*Math.exp(-x)+2*a;ok(H(2)<0&&H(3)>0&&H(30)<0,"XZ053 two crossings")}
near(simp(x=>4-6*x,0,1),1,1e-12,"XZ072 first moment");near(simp(x=>x*(4-6*x),0,1),0,1e-12,"XZ072 second moment");near(simp(x=>(4-6*x)**2,0,1),4,1e-12,"XZ072 norm");
for(let p of [.5,1,2])for(let R of [2,5,10])near(simp(x=>Math.sin(x)/x**p,1,R),-Math.cos(R)/R**p+Math.cos(1)-p*simp(x=>Math.cos(x)/x**(p+1),1,R),1e-9,"XZ073 IBP");
for(let p of [0,.5,1]){let eps=.001,v=p===1?Math.log(.5/eps):(.5**(1-p)-eps**(1-p))/(1-p);near(simp(x=>x**(-p),eps,.5,100000),v,1e-9,"XZ074 endpoint")}
for(let x of [.001,.01,.1])near((Math.log1p(x)-x/(1+x))/x**2,.5,.07,"XZ079 zero");
for(let x of [2,4,8]){let tail=simp(u=>Math.exp(-2*x*u-u*u),0,12),y=1/tail;ok(y>2*x&&y/(2*x)<1+1/(2*x*x),"XZ094 critical")}
for(let x of [.1,.5,1,2]){let d=1-Math.log(x),y=x/d,yp=1/d+1/d**2;near(yp,y/x+(y/x)**2,1e-12,"XZ095");let E=Math.exp(-2*x),z=2*E/(3-E),zp=12*E/(3-E)**2;near(zp,z*(z+2),1e-12,"XZ099")}
return count;
}
console.log(runTests()+" finite checks passed; not a formal proof.");
