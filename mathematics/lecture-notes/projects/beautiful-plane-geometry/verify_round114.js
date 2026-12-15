"use strict";
function verify(){
let count=0; const le=(x,y)=>{if(!Number.isFinite(x)||!Number.isFinite(y)||x>y+1e-9*Math.max(1,Math.abs(x),Math.abs(y)))throw Error(`${x} > ${y}`);count++};
const eq=(x,y)=>{le(x,y);le(y,x)};
for(let i=1;i<=24;i++)for(let j=1;j<=20;j++){
 const angles=[i/5,j/7,1].map(x=>x*2*Math.PI/(i/5+j/7+1)),mu=2*Math.PI/3;
 const ratio=angles.reduce((a,x)=>a*Math.sin(x/2),2)/(3*Math.sqrt(3)/4),variance=angles.reduce((a,x)=>a+(x-mu)**2,0);
 le(ratio,Math.exp(-variance/8));
 const n=4+i%12,m=2*Math.PI/n,eps=m/4,th=Array.from({length:n},(_,k)=>m*(1+.6*Math.cos(2*Math.PI*k/n+j/7)));
 const variance2=th.reduce((a,x)=>a+(x-m)**2,0),gap=(n*Math.sin(m)-th.reduce((a,x)=>a+Math.sin(x),0))/2;
 // n=4: maximum 1.6*m<pi-eps
 le(eps,Math.min(...th));le(Math.max(...th),Math.PI-eps);le(Math.sin(eps)*variance2/4,gap);le(gap,variance2/4);
 const a=2+i/8,b=1+j/23,phi=j/9,co=Math.cos(phi),si=Math.sin(phi),A=co*co/(a*a)+si*si/(b*b),B=si*si/(a*a)+co*co/(b*b),C=co*si*(1/(b*b)-1/(a*a)),D=1/(a*b);
 // independently scale rectangle with displaced center to fit ellipse
 const p0=.5+i/20,q0=.3+j/21,c0=[.1*j/20,.1*i/24],verts=[];for(const u of [-1,1])for(const v of [-1,1])verts.push([c0[0]+u*p0*co-v*q0*si,c0[1]+u*p0*si+v*q0*co]);
 const scale=1/Math.sqrt(Math.max(...verts.map(z=>z[0]**2/a**2+z[1]**2/b**2))),p=p0*scale,q=q0*scale,qc=scale**2*(c0[0]**2/a**2+c0[1]**2/b**2),sigma=2*p*q/(a*b);
 le(qc,1-sigma);le(Math.abs(C),D*(1-sigma*sigma)/(2*sigma));le((Math.sqrt(A)*p-Math.sqrt(B)*q)**2,1-sigma);
 // rectangle: exact diameter, perimeter and minimum width
 const x=1+i/6,y=j/20,d=Math.hypot(x,y),h=d-Math.min(x,y),L=2*(x+y);le(h*h/d,Math.PI*d-L);
 // tangent polygons with positive external turning angles strictly below pi
 const m0=Math.PI/n,ts=Array.from({length:n},(_,k)=>m0*(1+.8*Math.cos(2*Math.PI*k/n+i/7+j/10))),c=(m0/(Math.cos(m0)**2)-Math.tan(m0))/(m0*m0);
 eq(ts.reduce((a,x)=>a+x,0),Math.PI);le(0,c);
 for(const x of ts)le(c*(x-m0)**2,Math.tan(x)-Math.tan(m0)-(x-m0)/(Math.cos(m0)**2));
 le(c*ts.reduce((a,x)=>a+(x-m0)**2,0),ts.reduce((a,x)=>a+Math.tan(x),0)-n*Math.tan(m0));
}
return count;
}
console.log(`round114: ${verify()} checks passed`);
