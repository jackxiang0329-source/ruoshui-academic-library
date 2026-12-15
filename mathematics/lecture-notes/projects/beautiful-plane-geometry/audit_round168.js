'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['ellipserectangle','diameterperimeter','constructible','trisection'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},area=p=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2,per=p=>p.reduce((s,a,i)=>s+d(a,p[(i+1)%p.length]),0),diam=p=>Math.max(...p.flatMap(a=>p.map(b=>d(a,b)))),width=(p,u)=>Math.max(...p.map(x=>dot(x,u)))-Math.min(...p.map(x=>dot(x,u))),rad=x=>x*Math.PI/180,unit=t=>[Math.cos(t),Math.sin(t)],pts=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
name='ellipserectangle';{
 const q=([x,y])=>x*x/9+y*y/4,p=[[-3/Math.sqrt(2),-2/Math.sqrt(2)],[3/Math.sqrt(2),-2/Math.sqrt(2)],[3/Math.sqrt(2),2/Math.sqrt(2)],[-3/Math.sqrt(2),2/Math.sqrt(2)]],r=[[2,0],[0,2],[-2,0],[0,-2]];for(const v of p)ck(q(v),1);for(const v of r)ck(q(v),v[0]===0?1:4/9);ck(area(p),12);ck(area(r),8);ck(dot(sub(r[1],r[0]),sub(r[2],r[1])));on('({-3/sqrt(2)},{-2/sqrt(2)})','(2,0)--(0,2)--(-2,0)--(0,-2)','{(2,0),(-2,0)}','空心点：椭圆内部');
 for(const a of [1,2,3])for(const b of [1,2,4])for(let k=0;k<=90;k+=5){const e=unit(rad(k)),f=[-e[1],e[0]],Q=(u,v)=>u[0]*v[0]/(a*a)+u[1]*v[1]/(b*b),A=Q(e,e),B=Q(f,f),C=Q(e,f),D=1/(a*b),m=2/(Math.sqrt(A*B)+Math.abs(C)),p=Math.sqrt(m/4*Math.sqrt(B/A)),q=Math.sqrt(m/4*Math.sqrt(A/B));ck(A*B-C*C,D*D);ck(4*p*q,m);ck(A*p*p,B*q*q);let hi=0;for(const i of [-1,1])for(const j of [-1,1]){const v=add(mul(e,i*p),mul(f,j*q));ok(Q(v,v)<=1+1e-9);hi=Math.max(hi,Q(v,v));}ck(hi,1);ok(m<=2*a*b+1e-9);const s=m/(2*a*b);ok(Math.abs(C)<=D*(1-s*s)/(2*s)+1e-9);}
}
name='diameterperimeter';{
 const panels=src[name].split('\\begin{scope}').slice(1);ck(panels.length,2);for(const [i,panel] of panels.entries()){const {A,B,P,Q}=pts(panel),v=[A,Q,B,P],D=diam(v),w=width(v,[0,1]),L=per(v);ck(D,4);ck(w,1.5);ck(d(A,B),D);ck(L,i?Math.sqrt(73):2*Math.sqrt(5)+Math.sqrt(17));ok(L>=2*Math.sqrt(D*D+w*w)-1e-9);if(i){pt(mul(add(A,B),.5),mul(add(P,Q),.5));ck(dot(sub(A,B),sub(P,Q)));}else ok(L>Math.sqrt(73));}
 for(const w of [.01,.1,.5,1,2,3,4]){const p=[[-2,0],[0,-w/2],[2,0],[0,w/2]],D=diam(p),L=per(p);ck(D,4);ck(L,2*Math.sqrt(16+w*w));ok(L<=Math.PI*D);let h=0;for(let k=0;k<180;k++){const W=width(p,unit(rad(k)));ok(W<=D+1e-9);h=Math.max(h,D-W);}ok(h*h/D<=Math.PI*D-L+1e-9);}
 on('L=2\\sqrt5+\\sqrt{17}>\\sqrt{73}','L=\\sqrt{73}','right angle=B--O--P');
}
name='constructible';{
 const {A,B,C}=pts(src[name]),H=[1,Math.sqrt(3)],O=mul(add(A,B),.5);ck(d(H,O),d(A,O));ck(dot(sub(A,H),sub(B,H)));ck(dot(sub(B,C),sub(H,C)));ck(d(C,H)**2,d(A,C)*d(C,B));on('(1,{sqrt(3)})','right angle=B--H--A','right angle=B--C--H','CH^2=AC\\cdot CB=3');for(const u of [.001,.01,.1,.5,1,2,3,5,10,100]){const A=[0,0],B=[1+u,0],C=[1,0],H=[1,Math.sqrt(u)],O=mul(add(A,B),.5);ck(d(H,O),d(A,O));ck(dot(sub(A,H),sub(B,H)));ck(dot(sub(B,C),sub(H,C)));ck(d(C,H)**2,u);}
}
name='trisection';{
 const x=2*Math.cos(rad(20)),f=x=>x*x*x-3*x-1;ck(f(x));ok(f(1)!==0&&f(-1)!==0);on('(20:2.5)','(40:2.5)','(60:2.7)','虚线：目标射线','x^3-3x-1=0');for(let k=0;k<=180;k++){const roots=[0,1,2].map(j=>2*Math.cos(rad((k+360*j)/3)));for(const r of roots)ck(r*r*r-3*r,2*Math.cos(rad(k)));ok(roots[0]>=Math.max(...roots)-1e-9);ck(roots.reduce((s,r)=>s+r,0));}ck(2*Math.cos(rad(90/3)),Math.sqrt(3));
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
