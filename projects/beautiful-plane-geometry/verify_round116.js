"use strict";
function verify(){
let count=0;const ok=x=>{if(!x)throw Error("check "+count);count++};const eq=(a,b)=>ok(a===b);const near=(a,b)=>ok(Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<=1e-9*Math.max(1,Math.abs(a),Math.abs(b)));const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const cube=n=>Math.round(Math.cbrt(n))**3===n;
for(let a=1;a<=32;a++)for(let b=1;b<=32;b++)if(gcd(a,b)===1){let found=false;for(let u=1;u<=a;u++)for(let v=1;v<=b;v++)if(u**3*b===v**3*a)found=true;eq(found,cube(a)&&cube(b))}
for(let j=0;j<=180;j++){const theta=j*Math.PI/180,roots=[0,1,2].map(k=>2*Math.cos((theta+2*k*Math.PI)/3));for(const x of roots)near(x**3-3*x,2*Math.cos(theta));near(Math.max(...roots),roots[0])}
for(let p=-20;p<=20;p++)for(let q=1;q<=20;q++)if(gcd(p,q)===1){const a=q*q-p*p,b=q*q+p*p;const allowed=[-2,-1,0,1,2].some(k=>2*a===k*b);eq(allowed,p===0||Math.abs(p)===q)}
for(let l=2;l<=20;l++)for(let m=1;m<l;m++)for(let i=1;i<20;i++){
const p=l-m+2*m*i/20,K=l*l-m*m,x=(p*p+K)/(2*p),h2=l*l-x*x;ok(h2>0);const z=K/p;near(p*z,K);near((p-x)**2+h2,m*m);near((z-x)**2+h2,m*m);near((p+z)/2,x);ok(z>l-m&&z<l+m);
}
for(let r=2;r<=30;r++){const pts=[];for(let cluster=0;cluster<3;cluster++)for(let j=1;j<r;j++){const d=12*r,bc=[j,r+j];const p=[0,0,0];p[cluster]=d-bc[0]-bc[1];p[(cluster+1)%3]=bc[0];p[(cluster+2)%3]=bc[1];pts.push(p);eq(p.reduce((a,x)=>a+x,0),d);ok(3*p[(cluster+1)%3]<d&&3*p[(cluster+2)%3]<d)}
eq(new Set(pts.map(x=>x.join(","))).size,3*r-3);for(let k=0;k<3;k++)eq(pts.filter(p=>3*p[k]>=12*r).length,r-1)}
return count;
}
console.log(`round116: ${verify()} checks passed`);
