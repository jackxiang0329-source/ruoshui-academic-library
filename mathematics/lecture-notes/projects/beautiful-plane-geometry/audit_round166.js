'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['isodiametric','differenceperimeter','rogersshephard','mixedarea'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},unit=t=>[Math.cos(t),Math.sin(t)],area=p=>Math.abs(p.reduce((s,v,i)=>s+cross(v,p[(i+1)%p.length]),0))/2,per=p=>p.reduce((s,v,i)=>s+d(v,p[(i+1)%p.length]),0),edges=p=>p.map((v,i)=>sub(p[(i+1)%p.length],v)),support=(p,u)=>Math.max(...p.map(v=>dot(v,u))),width=(p,u)=>support(p,u)+support(p,mul(u,-1));
function hull(p){const a=[...new Map(p.map(v=>[v.join(','),v])).values()].sort((u,v)=>u[0]-v[0]||u[1]-v[1]);if(a.length<2)return a;function half(a){const b=[];for(const v of a){while(b.length>1&&cross(sub(b.at(-1),b.at(-2)),sub(v,b.at(-1)))<=1e-10)b.pop();b.push(v);}return b;}return [...half(a).slice(0,-1),...half([...a].reverse()).slice(0,-1)];}
const sum=(p,q,t=1)=>hull(p.flatMap(a=>q.map(b=>add(a,mul(b,t))))),diff=p=>sum(p,p,-1),poly=()=>[...src[name].matchAll(/\\fill\[[^\]]+\] ((?:\([-\d.]+,[-\d.]+\)--)+cycle);/g)].map(m=>[...m[1].matchAll(/\(([-\d.]+),([-\d.]+)\)/g)].map(v=>v.slice(1).map(Number))),rect=()=>[...src[name].matchAll(/\\fill\[[^\]]+\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);/g)].map(m=>{const [a,b,c,e]=m.slice(1).map(Number);return [[a,b],[c,b],[c,e],[a,e]];});
function sameHull(p,q){ck(p.length,q.length);for(const v of p)ok(q.some(w=>d(v,w)<1e-8));}
name='isodiametric';{
 const A=[0,Math.sqrt(3)],B=[-1,0],C=[1,0],E=[0,Math.sqrt(3)-2],arcs=[[A,240,300,B,C],[B,0,60,C,A],[C,120,180,A,B]];for(const [o,a,b,p,q] of arcs){pt(add(o,mul(unit(a*Math.PI/180),2)),p);pt(add(o,mul(unit(b*Math.PI/180),2)),q);ck(d(p,q),2);}ck(d(A,E),2);ck(area([A,B,C])+3*(2*Math.PI/3-Math.sqrt(3)),2*(Math.PI-Math.sqrt(3)));ok(2*(Math.PI-Math.sqrt(3))<Math.PI);
 function h(t){const u=unit(t),deg=((t*180/Math.PI)%360+360)%360;return Math.max(...arcs.flatMap(([o,a,b,p,q])=>[dot(p,u),dot(q,u),...(deg>=a-1e-9&&deg<=b+1e-9?[dot(o,u)+2]:[])]));}
 for(let i=0;i<360;i++)ck(h(i*Math.PI/180)+h(i*Math.PI/180+Math.PI),2);on('(B) arc (240:300:2) arc (0:60:2) arc (120:180:2)','(0,{sqrt(3)-2})','{$w=2$}','2(\\pi-\\sqrt3)<\\pi');
}
name='differenceperimeter';{
 const [K,N,D]=poly();sameHull(hull(K.map(v=>mul(v,-1))),N);sameHull(diff(K),D);ck(per(D),2*per(K));const es=edges(K);for(const v of edges(D)){ok(es.some(w=>d(v,w)<1e-8||d(v,mul(w,-1))<1e-8));}for(let i=0;i<180;i++){const u=unit(i*Math.PI/180);ck(width(D,u),2*width(K,u));ck(support(D,u),width(K,u));}on('三种线型对应三对等长边','\\operatorname{per}(K-K)=2\\operatorname{per}(K)');
}
name='rogersshephard';{
 const [S,DS]=rect(),[T,DT]=poly();sameHull(diff(S),DS);sameHull(diff(T),DT);ck(area(S),1);ck(area(DS),4);ck(area(T),.5);ck(area(DT),3);for(const [p,r] of [[S,4],[T,6]]){for(const v of diff(p))ok(diff(p).some(w=>d(w,mul(v,-1))<1e-8));ck(area(diff(p))/area(p),r);}
 for(let i=-12;i<=12;i++)for(let j=-12;j<=12;j++){const x=i/8,y=j/8,g=Math.max(Math.abs(x),Math.abs(y),Math.abs(x+y)),s=Math.max(0,1+Math.min(0,x+y)-Math.max(0,x)-Math.max(0,y));ck(s,Math.max(0,1-g));ck(s*s/2,.5*Math.max(0,1-g)**2);}
 for(const [a,b,c,e] of [[2,1,1,3],[-2,1,1,2],[.5,2,3,-1]]){const M=v=>[a*v[0]+b*v[1],c*v[0]+e*v[1]];for(const p of [S,T])ck(area(diff(p.map(M)))/area(p.map(M)),area(diff(p))/area(p));}on('|K-K|/|K|=4','|K-K|/|K|=6');
}
name='mixedarea';{
 const [K,R,U,L]=rect();ck(area(K),6);ck(area(R),2);ck(area(U),3);ck(area(L),1);const Q=L.map(v=>sub(v,L[0]));ck(area(sum(K,Q)),12);ck((area(sum(K,Q))-area(K)-area(Q))/2,2.5);
 const T=[[0,0],[1,0],[0,1]],N=T.map(v=>mul(v,-1)),P=[[0,0],[3,0],[2,2],[0,1]],seg=[[0,0],[2,1]],point=[[3,5]];
 for(const [p,q] of [[K,Q],[T,N],[P,T],[P,seg],[seg,P],[P,point],[seg,[[0,0],[1,3]]],[seg,point]]){const A=area(p),B=area(q),M=(area(sum(p,q))-A-B)/2;ck(M,(area(sum(q,p))-A-B)/2);for(const t of [0,.125,.5,1,2,4,10])ck(area(sum(p,q,t)),A+2*t*M+t*t*B);if(A>0){let s=0;for(const v of edges(p)){const l=Math.hypot(...v),u=[v[1]/l,-v[0]/l];s+=l*support(q,u);}ck(s,2*M);}}
 ck((area(sum(T,N))-1)/2,1);ck(area(sum(seg,[[0,0],[1,3]])),5);on('{$2t$}','{$3t$}','{$t^2$}','|K+tL|=6+5t+t^2','M(K,L)=5/2');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
