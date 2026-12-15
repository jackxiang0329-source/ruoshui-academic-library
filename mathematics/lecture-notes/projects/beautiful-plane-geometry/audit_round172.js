'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['gerretsenlower','gerretsenupper','mediansquares','mediantriangle'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d2=(a,b)=>dot(sub(a,b),sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},mid=(a,b)=>mul(add(a,b),.5),area=([a,b,c])=>Math.abs(cross(sub(b,a),sub(c,a)))/2,polar=(t,r)=>[r*Math.cos(t*Math.PI/180),r*Math.sin(t*Math.PI/180)],pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+)([:,])([-\d.]+)\);/g)].map(m=>[m[1],m[3]===':'?polar(+m[2],+m[4]):[+m[2],+m[4]]]));
const sum=a=>a.reduce((s,x)=>s+x,0),prod=a=>a.reduce((s,x)=>s*x,1),pair=([x,y,z])=>x*y+y*z+z*x,disc=([x,y,z])=>((x-y)*(y-z)*(z-x))**2,schur=a=>sum(a)**3-4*sum(a)*pair(a)+9*prod(a),decomp=a=>{const [x,y,z]=[...a].sort((a,b)=>b-a);return (x-y)**2*(x+y-z)+z*(x-z)*(y-z);};
function fromDiff(x){const s=sum(x),a=x.map(v=>s-v),D=Math.sqrt(s*prod(x)),r=D/s,R=prod(a)/(4*D);return {a,s,r,R,D};}
function tri(p){const a=p.map((_,i)=>Math.sqrt(d2(p[(i+1)%3],p[(i+2)%3]))),s=sum(a)/2,D=area(p);return {a,s,D,r:D/s,R:prod(a)/(4*D)};}
function tangency(p,I,r){for(let i=0;i<3;i++){const a=p[i],b=p[(i+1)%3];ck(Math.abs(cross(sub(b,a),sub(I,a)))/Math.sqrt(d2(a,b)),r);}}
const samples=[.05,.125,.5,1,2,8,20];
name='gerretsenlower';{
 const {A,B,C,O,I,T}=pts(),p=[A,B,C],{s,r,R}=tri(p);ck(s,6);ck(r,1);ck(R,2.5);for(const a of p)ck(d2(a,O),R*R);tangency(p,I,r);ck(d2(I,T),r*r);ck(dot(sub(I,T),sub(C,B)));ck(d2(O,[4.5,1.5]),R*R);ck(s*s-16*R*r+5*r*r,1);on('(O)--(4.5,1.5)','right angle=I--T--C','s^2-16Rr+5r^2=1>0');
 for(const x of samples)for(const y of samples)for(const z of samples){const v=[x,y,z],{s,r,R}=fromDiff(v),S=schur(v);ck(S,decomp(v));ck(s*(s*s-16*R*r+5*r*r),S);ok(decomp(v)>=0);ck(Number(decomp(v)===0),Number(x===y&&y===z));}
 for(const e of [.5,.1,.01,.001,.0001,.00001]){const {s,r,R}=fromDiff([1,1,e]),C=(s*s-27*r*r)/(R*r-2*r*r);ck(C,16+2*e);ok(C>16);}
}
name='gerretsenupper';{
 const {A,B,C,O,T}=pts(),p=[A,B,C],{s,r,R}=tri(p);for(const a of p)ck(d2(a,O),4);tangency(p,O,1);ck(r,1);ck(R,2);ck(s*s,27);ck(d2(O,T),1);ck(dot(sub(O,T),sub(C,B)));ck(4*R*R+4*R*r+3*r*r-s*s);on('right angle=O--T--C','27=16+8+3');
 for(const x of samples)for(const y of samples)for(const z of samples){const v=[x,y,z],{s,r,R}=fromDiff(v),u=[x*y,y*z,z*x],D=disc(v),S=schur(u),gap=4*R*R+4*R*r+3*r*r-s*s;const scale=Math.max(1,sum(u)**3);ck(S/scale,decomp(u)/scale);ck(4*s*s*r*r*gap/scale,(D+4*S)/scale);ok(decomp(u)>=0&&D>=0);ck(Number(D+4*decomp(u)===0),Number(x===y&&y===z));}
}
function med(p){return p.map((a,i)=>sub(mid(p[(i+1)%3],p[(i+2)%3]),a));}
function sq(a){return dot(a,a);}
name='mediansquares';{
 const {A,B,C,M,D}=pts();pt(M,mid(B,C));ck(dot(sub(A,D),sub(C,B)));ck(D[0]-M[0],-2.6);ck(d2(B,M),4);ck(d2(M,C),4);ck(d2(A,M),12.52);ck(d2(A,B)+d2(A,C),33.04);on('t=\\overline{MD}=-2.6','AM^2=12.52');
 for(const a of [-5,-2,0,1,2,5])for(const h of [.1,1,2,5])for(const b of [1,2,4]){const p=[[a,h],[-b,0],[b,0]],l=p.map((_,i)=>d2(p[(i+1)%3],p[(i+2)%3])),m=med(p).map(sq);for(let i=0;i<3;i++)ck(4*m[i],2*l[(i+1)%3]+2*l[(i+2)%3]-l[i]);ck(sum(m),.75*sum(l));}
}
name='mediantriangle';{
 const {A,B,C,P}=pts();function check(p,P){const m=med(p),Q=add(P,m[0]),R=add(Q,m[1]),q=[P,Q,R],G=mul(p.reduce(add),1/3);pt(sub(P,R),m[2]);for(let i=0;i<3;i++)pt(add(p[i],mul(m[i],2/3)),G);ck(area(q),.75*area(p));ok(area(q)>0);const n=med(q).map(sq),a=p.map((_,i)=>d2(p[(i+1)%3],p[(i+2)%3])); // q edges P->Q,Q->R,R->P correspond to m_a,m_b,m_c.
 for(let i=0;i<3;i++)ck(n[(i+2)%3],9*a[i]/16);
 const w=med([q[2],q[0],q[1]]); // ordered opposite edges are m_a,m_b,m_c.
 for(let i=0;i<3;i++)ck(sq(w[i]),9*a[i]/16);
 }
 check([A,B,C],P);ck(area([A,B,C]),6);on('(P)+(M)-(A)','(Q)+(N)-(B)','(A)!2/3!(M)','[PQR]=\\frac34[ABC]=\\frac92');
 for(const a of [-5,-2,0,1,2,5])for(const h of [.1,1,2,5])for(const b of [1,2,4])check([[a,h],[-b,0],[b,0]],[2,-3]);
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
