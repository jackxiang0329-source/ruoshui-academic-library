'use strict';
const fs=require('node:fs'), path=require('node:path');
const names=['brocardcircle','fermat','napoleoncentroid','varignon','japanrectangle','brahmperp'];
const root=process.argv[2] || path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let counts={},name='',max=0;
const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+x+' != '+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1;};
const ok=x=>ck(Number(x),1),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,e)=>ck(dot(sub(b,a),sub(e,c))),unit=a=>mul(a,1/Math.hypot(...a)),angle=(a,b)=>Math.atan2(Math.abs(cross(a,b)),dot(a,b)),area=(...p)=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2,polar=(t,r)=>[r*Math.cos(t*Math.PI/180),r*Math.sin(t*Math.PI/180)],foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a)))),centroid=p=>mul(p.reduce(add,[0,0]),1/p.length);
const num=s=>{s=s.replace(/[{}]/g,'');if(s.includes('/')){const [a,b]=s.split('/').map(Number);return a/b;}return Number(s);};
const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+|\{[-\d./]+\})([:,])([-\d.]+|\{[-\d./]+\})\);/g)].map(m=>[m[1],m[3]===':'?polar(num(m[2]),num(m[4])):[num(m[2]),num(m[4])]]));
const pts=()=>parse(src[name]),on=(...s)=>ok(s.every(x=>src[name].includes(x))),incenter=(a,b,c)=>mul(add(add(mul(a,d(b,c)),mul(b,d(c,a))),mul(c,d(a,b))),1/(d(b,c)+d(c,a)+d(a,b)));
name='brocardcircle';{
 const {A,B,C,O,K,P,Q}=pts(),J=mid(O,K),H=mid(P,Q),a=d(B,C)**2,b=d(C,A)**2,c=d(A,B)**2,S=a+b+c,T=a*b+b*c+c*a;
 const bary=(x,y,z)=>mul(add(add(mul(A,x),mul(B,y)),mul(C,z)),1/(x+y+z));
 pt(K,bary(a,b,c));pt(P,bary(a*c,a*b,b*c));pt(Q,bary(a*b,b*c,c*a));
 for(const v of [A,B,C])ck(d(O,v),2.5);for(const v of [O,K,P,Q])ck(d(J,v),Math.sqrt(193)/20);
 perp(O,P,P,K);perp(O,Q,Q,K);ck(d(O,P),d(O,Q));ck(d(O,P)**2,2.5**2-a*b*c/T);ck(d(O,K)**2,2.5**2-3*a*b*c/S**2);
 col(O,K,H);perp(P,Q,O,K);ck(d(P,H),d(H,Q));pt(H,add(O,mul(sub(K,O),d(O,P)**2/d(O,K)**2)));
 on('$(P)!.5!(Q)$','$(O)!.5!(K)$','right angle=P--H--O','(P)--(Q)');
}
name='fermat';{
 const [l,r]=src[name].split('\\begin{scope}').slice(1).map(parse),{A,B,C,F}=l,v=[A,B,C].map(p=>sub(p,F));
 for(let i=0;i<3;i++){ck(angle(v[i],v[(i+1)%3]),2*Math.PI/3);ok(angle(sub([A,B,C][(i+1)%3],[A,B,C][i]),sub([A,B,C][(i+2)%3],[A,B,C][i]))<2*Math.PI/3);}
 pt(v.map(unit).reduce(add,[0,0]),[0,0]);ck(v.reduce((s,p)=>s+Math.hypot(...p),0)**2,(d(A,B)**2+d(B,C)**2+d(C,A)**2+4*Math.sqrt(3)*area(A,B,C))/2);
 ck(angle(sub(r.B,r.A),sub(r.C,r.A)),130*Math.PI/180);ok(angle(sub(r.B,r.A),sub(r.C,r.A))>=2*Math.PI/3);ok(Math.hypot(...add(unit(sub(r.B,r.A)),unit(sub(r.C,r.A))))<1);
 on('A=F','120^\\circ','130^\\circ');
}
name='napoleoncentroid';{
 const {A,B,C,G,U1,U2,U3,V1,V2,V3}=pts(),U=[U1,U2,U3],V=[V1,V2,V3],p=[A,B,C],D=area(...p),s=p.reduce((t,a,i)=>t+d(a,p[(i+1)%3])**2,0);
 pt(G,centroid(p));pt(G,centroid(U));pt(G,centroid(V));
 for(let i=0;i<3;i++){const a=p[i],b=p[(i+1)%3],e=sub(b,a),m=mid(a,b),n=mul([e[1],-e[0]],1/(2*Math.sqrt(3)));pt(U[i],add(m,n));pt(V[i],sub(m,n));ck(d(U[i],U[(i+1)%3])**2,s/6+2*D/Math.sqrt(3));ck(d(V[i],V[(i+1)%3])**2,s/6-2*D/Math.sqrt(3));}
 ck(area(...U)-area(...V),D);on('(U1)--(U2)--(U3)--cycle','(V1)--(V2)--(V3)--cycle');
}
name='varignon';{
 const {A,B,C,D}=pts(),[E,F,G,H]=[mid(A,B),mid(B,C),mid(C,D),mid(D,A)];
 pt(sub(F,E),mul(sub(C,A),.5));pt(sub(G,F),mul(sub(D,B),.5));pt(sub(F,E),sub(G,H));pt(sub(G,F),sub(H,E));ck(area(E,F,G,H),area(A,B,C,D)/2);ck(2*(d(E,F)+d(F,G)),d(A,C)+d(B,D));
 on('$(A)!.5!(B)$','$(B)!.5!(C)$','$(C)!.5!(D)$','$(D)!.5!(A)$');ok(src[name].indexOf('\\fill[teal!15]')<src[name].indexOf('(A)--(C) (B)--(D)'));
}
name='japanrectangle';{
 const {A,B,C,D,P,Q,R,S,M,N,K,L}=pts();for(const [p,a,b,c] of [[P,A,B,C],[Q,A,B,D],[R,A,C,D],[S,B,C,D]])pt(p,incenter(a,b,c));for(const p of [A,B,C,D,M,N,K,L])ck(Math.hypot(...p),3);
 pt(M,polar(60,3));pt(N,polar(155,3));pt(K,polar(257.5,3));pt(L,polar(342.5,3));
 pt(sub(Q,P),sub(R,S));pt(sub(R,Q),sub(S,P));perp(P,Q,Q,R);perp(M,K,N,L);
 for(const [a,b,u,v] of [[P,Q,M,K],[R,S,M,K],[Q,R,N,L],[S,P,N,L]]){col(u,v,mid(a,b));perp(a,b,u,v);ok(d(a,b)>0);}
 on('right angle=Q--P--S','(M)--(K) (N)--(L)');
}
name='brahmperp';{
 const {A,B,C,D,O}=pts(),M=mid(C,D),T=foot(O,A,B),J=[1,.25];for(const p of [A,B,C,D])ck(d(J,p),Math.sqrt(65)/4);
 col(A,C,O);col(B,D,O);perp(A,C,B,D);ck(d(A,O)*d(C,O),d(B,O)*d(D,O));col(C,D,M);ck(d(C,M),d(D,M));col(M,T,O);col(A,B,T);perp(M,T,A,B);on('$(C)!.5!(D)$','$(A)!(O)!(B)$','right angle=B--O--C','right angle=O--T--A');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
