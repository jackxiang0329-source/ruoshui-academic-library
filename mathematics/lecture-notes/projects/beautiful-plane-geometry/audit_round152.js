'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['isogonalconic','isotomicconic','recthyperorth','feuerbachconic','kiepert','simsonangle'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let counts={},name='',max=0;
const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+x+' != '+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1;};
const ok=x=>ck(Number(x),1),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,e)=>ck(dot(sub(b,a),sub(e,c))),mid=(a,b)=>mul(add(a,b),.5),foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a)))),angle=(a,b)=>Math.atan2(Math.abs(cross(a,b)),dot(a,b)),bary=(p,w)=>mul(p.map((v,i)=>mul(v,w[i])).reduce(add,[0,0]),1/w.reduce((s,x)=>s+x,0));
const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
const pts=()=>parse(src[name]),on=(...s)=>ok(s.every(x=>src[name].includes(x)));
name='isogonalconic';{
 const {A,B,C,O,P}=pts(),p=[A,B,C],w=[1,1,-2],a=d(B,C)**2,b=d(C,A)**2,c=d(A,B)**2;
 ck(w.reduce((s,x)=>s+x,0));pt(P,bary(p,[a/w[0],b/w[1],c/w[2]]));for(const v of [...p,P])ck(d(O,v),Math.sqrt(5));
 const m=src[name].match(/->,line width=\.8pt\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\)/),dir=sub([+m[3],+m[4]],[+m[1],+m[2]]),expected=sub(add(A,B),mul(C,2));ck(cross(dir,expected));ok(dot(dir,expected)>0);on('(O) circle (2.236067977)');
}
name='isotomicconic';{
 const {A,B,C,G,P}=pts(),p=[A,B,C],w=[1,1,-2];pt(G,bary(p,[1,1,1]));pt(P,bary(p,w.map(x=>1/x)));for(const v of [...p,P])ck((v[0]-G[0])**2/(16/3)+(v[1]-G[1])**2/4,1);
 for(const [u,v,t] of [[A,B,C],[B,C,A],[C,A,B]]){const m=mid(v,t);col(u,m,G);}ck(Math.PI*4/Math.sqrt(3)*2/(Math.abs(cross(sub(B,A),sub(C,A)))/2),4*Math.PI/(3*Math.sqrt(3)));on('x radius={4/sqrt(3)},y radius=2','(P)--(A) (P)--(B) (P)--(C)');
}
name='recthyperorth';{
 const {A,B,C,H}=pts(),p=[A,B,C];for(const v of [...p,H])ck(v[0]*v[1],1);for(let i=0;i<3;i++)perp(p[i],H,p[(i+1)%3],p[(i+2)%3]);pt(H,[-1/(A[0]*B[0]*C[0]),-A[0]*B[0]*C[0]]);on('plot (\\x,{1/\\x})','(-4,0)--(4,0) (0,-4)--(0,4)','{$xy=1$}');
}
name='feuerbachconic';{
 const {A,B,C,S,O,H}=pts(),p=[A,B,C],N=mid(O,H),R=d(O,A);for(const v of [...p,H])ck(v[0]*v[1],1);for(const v of p)ck(d(O,v),R);pt(H,sub(p.reduce(add,[0,0]),mul(O,2)));ck(d(O,mul(H,-1)),R);ck(d(N,S),R/2);for(let i=0;i<3;i++){const u=p[i],v=p[(i+1)%3],w=p[(i+2)%3],f=foot(u,v,w);perp(u,H,v,w);perp(u,f,v,w);col(v,w,f);ck(d(f,N),R/2);ck(d(mid(v,w),N),R/2);ck(d(mid(u,H),N),R/2);ok(d(f,S)>1e-6);}on('$(O)!.5!(H)$','$(B)!(A)!(C)$','$(C)!(B)!(A)$','$(A)!(C)!(B)$','dash dot,line width=1.1pt','(N) circle[radius=\\NineRad cm]');
}
name='kiepert';{
 const {A,B,C,D,E,F,X}=pts(),p=[A,B,C],q=[D,E,F],delta=cross(sub(B,A),sub(C,A))/2,t=.22;ok(delta>0);for(let i=0;i<3;i++){const u=p[i],v=p[(i+1)%3],w=p[(i+2)%3],e=sub(w,v),m=mid(v,w),g=q[i];pt(g,add(m,mul([e[1],-e[0]],t)));ck(d(g,v),d(g,w));ck(angle(sub(g,v),sub(w,v)),Math.atan(2*t));col(u,g,X);}const x=d(B,C)**2,y=d(C,A)**2,z=d(A,B)**2,s=x+y+z,L=[x,y,z].map(v=>2*delta+t*(s-2*v));pt(X,bary(p,L.map(v=>1/v)));const K=bary(p,[x,y,z]),O=bary(p,[x*(s-2*x),y*(s-2*y),z*(s-2*z)]),Y=bary(p,[x*L[0],y*L[1],z*L[2]]);col(O,K,Y);on('{D/B/C,E/C/A,F/A/B}','(A)--(D) (B)--(E) (C)--(F)');
}
name='simsonangle';{
 const {A,B,C,P,Q,D,E,F,Dp,Ep,Fp,W}=pts();for(const v of [A,B,C,P,Q])ck(Math.hypot(...v),2);pt(P,mul(Q,-1));for(const [p,f,u,v] of [[P,D,B,C],[P,E,C,A],[P,F,A,B],[Q,Dp,B,C],[Q,Ep,C,A],[Q,Fp,A,B]]){pt(f,foot(p,u,v));perp(p,f,u,v);col(u,v,f);}col(D,E,F);col(Dp,Ep,Fp);col(D,E,W);col(Dp,Ep,W);perp(D,E,Dp,Ep);const lines=[...src[name].matchAll(/\\draw\[(?:key|accent,dash dot,line width=1\.1pt)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);/g)].map(m=>[[+m[1],+m[2]],[+m[3],+m[4]]]);ck(lines.length,2);for(const [i,[u,v]] of lines.entries()){for(const f of i?[Dp,Ep,Fp]:[D,E,F])col(u,v,f);col(u,v,W);}perp(...lines[0],...lines[1]);on('right angle=D--W--Dp');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
