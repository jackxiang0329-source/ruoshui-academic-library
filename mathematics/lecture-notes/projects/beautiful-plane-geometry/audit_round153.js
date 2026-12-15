'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['simsonmid','simsonconcurrence','steinerreflection','deltoid','parabolafoot','paraboladirectrix'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let counts={},name='',max=0;
const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+x+' != '+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1;};
const ok=x=>ck(Number(x),1),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,e)=>ck(dot(sub(b,a),sub(e,c))),mid=(a,b)=>mul(add(a,b),.5),foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a)))),polar=(t,r=1)=>[r*Math.cos(t*Math.PI/180),r*Math.sin(t*Math.PI/180)];
const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+)([:,])([-\d.]+)\);/g)].map(m=>[m[1],m[3]===':'?polar(+m[2],+m[4]):[+m[2],+m[4]]]));
const pts=()=>parse(src[name]),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sum=p=>p.reduce(add,[0,0]),cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
function feet(p,A,B,C){return [[A,B],[B,C],[C,A]].map(([a,b])=>{const f=foot(p,a,b);col(a,b,f);perp(p,f,a,b);return f;});}
name='simsonmid';{
 const {A,B,C,P}=pts(),H=sum([A,B,C]),M=mid(P,H),[D,E,F]=feet(P,A,B,C);for(const p of [A,B,C,P])ck(Math.hypot(...p),2.5);for(const [a,b,c] of [[A,B,C],[B,C,A],[C,A,B]])perp(a,H,b,c);col(D,E,F);col(E,F,M);ck(d(P,M),d(M,H));ok(d(D,F)>.4&&d(E,F)>.4&&d(D,E)>.4);on('$(P)!.5!(H)$','$(A)!(P)!(B)$','$(B)!(P)!(C)$','$(C)!(P)!(A)$','$(E)!-.12!(F)$','$(E)!1.12!(F)$');
}
name='simsonconcurrence';{
 const {A,B,C,P,Q,T,O}=pts(),R=2.65,H=sum([A,B,C]),X=mul(sum([H,P,Q,T]),.5);for(const p of [A,B,C,P,Q,T])ck(d(p,O),R);pt(cm(cm(P,Q),T),cm(cm(A,B),C));const ls=[...src[name].matchAll(/\(\$\(X\)\+\(([-\d.]+):2\.65\)\$\)--\(\$\(X\)\+\(([-\d.]+):2\.65\)\$\)/g)];ck(ls.length,3);for(const [i,p] of [P,Q,T].entries()){const [D,E,F]=feet(p,A,B,C),u=add(X,polar(+ls[i][1],R)),v=add(X,polar(+ls[i][2],R));col(D,E,F);col(u,v,D);col(u,v,E);col(u,v,F);col(u,v,mid(H,p));col(u,v,X);ok(d(u,v)>0);}on('$(O)!.5!(W)$','$(H)+(P)+(Q)+(T)$','densely dashed','dash dot');
}
name='steinerreflection';{
 const {A,B,C,P,D,E,F,Dp,Ep,Fp}=pts(),H=A,M=mid(P,H);for(const v of [A,B,C,P])ck(Math.hypot(...v),2);perp(A,B,A,C);for(const [f,g,u,v] of [[D,Dp,B,C],[E,Ep,C,A],[F,Fp,A,B]]){pt(f,foot(P,u,v));pt(g,sub(mul(f,2),P));perp(P,g,u,v);col(u,v,f);}col(D,E,F);col(Dp,Ep,Fp);col(Dp,Ep,H);col(D,E,M);ck(cross(sub(D,E),sub(Dp,Ep)));ck(d(Dp,Ep),2*d(D,E));on('$(P)!.5!(A)$','(Fp)--(Ep)','(F)--(E)');
}
name='deltoid';{
 const z=t=>add(polar(t),polar(-2*t,.5)),der=t=>sub(polar(t+90),polar(-2*t+90)),line=(x,t)=>cross(sub(x,polar(t,.5)),polar(-t/2));const ts=src[name].match(/\\foreach \\t in \{([^}]+)\}/)[1].split(',').map(Number);ck(ts.length,12);on('cos(\\t)+.5*cos(2*\\t)','sin(\\t)-.5*sin(2*\\t)','cos(-\\t/2)','sin(-\\t/2)','0/1/above right,120/2/above left,240/3/below left');for(const t of ts){ck(line(z(t),t));ck(cross(der(t),polar(-t/2)));const s=t+.01,x=mul(sum([polar(t),polar(s),polar(-t-s)]),.5);ck(line(x,t));ck(line(x,s));ok(d(x,z(t))<.001);}for(const t of [0,120,240]){pt(z(t),polar(t,1.5));pt(der(t),[0,0]);ck(line(z(t),t));}
}
name='parabolafoot';{
 const {F}=pts(),a=F[0],ts=src[name].match(/\\foreach \\t\/\\i in \{([^}]+)\}/)[1].split(',').map(s=>+s.split('/')[0]);ck(a,.7);ck(F[1]);on('({.7*\\t*\\t','{1.4*\\t}','(0,{.7*\\t})','right angle=F--K\\i--T\\i');for(const t of ts){const K=[0,a*t],T=[a*t*t,2*a*t],u=[-a*t*t-3.1*t,-3.1],v=[-a*t*t+3.1*t,3.1];ck(T[1]**2,4*a*T[0]);col(u,v,K);col(u,v,T);pt(K,foot(F,u,v));perp(F,K,u,v);ck(d(F,T),T[0]+a);pt(K,mid(F,[-a,T[1]]));}
}
name='paraboladirectrix';{
 const {F,X,U,V}=pts(),a=F[0],u=U[1]/(2*a),v=V[1]/(2*a);ck(u*v,-1);pt(X,[a*u*v,a*(u+v)]);ck(X[0],-a);for(const [t,p] of [[u,U],[v,V]]){ck(p[0],a*t*t);ck(p[1]**2,4*a*p[0]);ck(X[0]-t*X[1]+a*t*t);ck(d(p,F),p[0]+a);}perp(U,X,X,V);col(U,V,F);ck(d(U,V),a*(u-v)**2);ok(d(U,V)>=4*a);on('(U)--(V)','right angle=U--X--V');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
