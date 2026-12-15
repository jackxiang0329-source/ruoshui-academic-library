'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['harmonicquad','harmonicpolar','lahire','contactchord','selfpolar','fivepoints'];
const root=process.argv[2]||path.join(__dirname,'figures');
let name='',max=0,counts={};
const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+x+' != '+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1;};
const ok=x=>ck(Number(x),1),sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),d=(a,b)=>Math.hypot(...sub(a,b)),ratio=(a,b,p,u)=>(p-a)*(u-b)/((p-b)*(u-a));
const num=s=>s==='{1/3}'?1/3:s==='{sqrt(3)/2}'?Math.sqrt(3)/2:s==='{-sqrt(3)/2}'?-Math.sqrt(3)/2:Number(s);
let src;const load=n=>{name=n;src=fs.readFileSync(path.join(root,n+'.tex'),'utf8');return Object.fromEntries([...src.matchAll(/\\coordinate \((\w+)\) at \((\{[^{}]+\}|[-\d.]+),(\{[^{}]+\}|[-\d.]+)\);/g)].map(m=>[m[1],[num(m[2]),num(m[3])]]));};
const on=(...s)=>ok(s.every(x=>src.includes(x))),ellipse=(p,a,b)=>p[0]**2/a**2+p[1]**2/b**2,polar=(p,q,a=1,b=1)=>p[0]*q[0]/a**2+p[1]*q[1]/b**2;
function det(m){if(m.length===1)return m[0][0];return m[0].reduce((s,x,i)=>s+(-1)**i*x*det(m.slice(1).map(r=>r.filter((_,j)=>j!==i))),0);}
{
 const {A,B,C,D,P,Q,T,U}=load(names[0]),p=[A,B,C,D];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<4;k++)ok(Math.abs(cross(sub(p[j],p[i]),sub(p[k],p[i])))>1e-6);
 for(const [a,b,c] of [[A,B,P],[C,D,P],[A,C,Q],[B,D,Q],[A,D,T],[B,C,T],[Q,T,U],[A,B,U]])col(a,b,c);
 ck(ratio(A[0],B[0],P[0],U[0]),-1);ok(P[0]<A[0]&&A[0]<U[0]&&U[0]<B[0]);on('(A,B;P,U)=-1','(U)--(T)');
}
{
 const {A,B,P,U,T,S,O}=load(names[1]),r=1.5;for(const p of [A,B,T,S])ck(d(O,p),r);for(const p of [T,S,U])ck(dot(P,p),r*r);ck(dot(U,P),r*r);ck(d(O,P)*d(O,U),r*r);for(const p of [T,S])ck(dot(sub(p,O),sub(P,p)));ck(ratio(A[0],B[0],P[0],U[0]),-1);on('right angle=O--T--P','right angle=P--S--O','OP\\cdot OU=R^2');
}
{
 const {P,Q}=load(names[2]);ck(polar(P,Q,2,1),1);ck(polar(Q,P,2,1),1);for(const p of [[1,-1.35],[1,1.75]])ck(polar(P,p,2,1),1);for(const p of [[-2,1.2],[4.5,-.1]])ck(polar(Q,p,2,1),1);ok(ellipse(P,2,1)>1&&ellipse(Q,2,1)>1);on('ell_P:x=1','ell_Q:x+5y=4');
}
{
 const {P,A,B}=load(names[3]);for(const p of [A,B]){ck(ellipse(p,2,1),1);ck(polar(p,P,2,1),1);ck(dot([p[0]/4,p[1]],sub(P,p)));ck(p[0],1);}ok(d(A,B)>0);ok(ellipse(P,2,1)>1);on('(P)--(A) (P)--(B)','ell_P:x=1','ell_A','ell_B');
}
{
 const {A,B,C,D,P,Q,T}=load(names[4]);for(const p of [A,B,C,D])ck(dot(p,p),1);for(const [a,b,c] of [[A,B,P],[C,D,P],[A,C,Q],[B,D,Q],[A,D,T],[B,C,T]])col(a,b,c);for(const [a,b] of [[P,Q],[Q,T],[T,P]])ck(dot(a,b),1);ok(Math.abs(cross(sub(Q,P),sub(T,P)))>1);ok(dot(Q,Q)<1&&dot(P,P)>1&&dot(T,T)>1);on('(Q)--(T) node','(P)--(T) node','(P)--(Q) node','ell_P','ell_Q','ell_T');
}
{
 const {A,B,C,D,E}=load(names[5]),p=[A,B,C,D,E];for(const v of p)ck(ellipse(v,3,2),1);for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++)ok(Math.abs(cross(sub(p[j],p[i]),sub(p[k],p[i])))>1e-6);
 const M=p.map(([x,y])=>[x*x,y*y,1,x*y,x,y]),v=Array.from({length:6},(_,i)=>(-1)**i*det(M.map(r=>r.filter((_,j)=>j!==i))));ok(Math.abs(v[2])>1);const w=v.map(x=>-x/v[2]);for(let i=0;i<6;i++)ck(w[i],[1/9,1/4,-1,0,0,0][i]);for(const r of M)ck(dot(r,w));ck(det([[w[0],w[3]/2,w[4]/2],[w[3]/2,w[1],w[5]/2],[w[4]/2,w[5]/2,w[2]]]),-1/36);on('dfrac{x^2}{9}+\\dfrac{y^2}{4}=1');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
