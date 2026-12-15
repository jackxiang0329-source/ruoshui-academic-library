"use strict";
// 第141轮：解析图源中的数值坐标；动态TikZ坐标依照构造独立重算，不是TikZ形式验证。
const fs=require("node:fs"), path=require("node:path");
function audit(src){
 const counts={};let name="",max=0;
 const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+": "+x+" != "+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],len=a=>Math.hypot(...a),dist=(a,b)=>len(sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),rot=(a,t)=>[a[0]*Math.cos(t)-a[1]*Math.sin(t),a[0]*Math.sin(t)+a[1]*Math.cos(t)],foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a)))),angle=(a,b)=>Math.atan2(Math.abs(cross(a,b)),dot(a,b)),eqpt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1])},tri=(a,b,c)=>{ck(dist(a,b),dist(b,c));ck(dist(b,c),dist(c,a))};
 const coords=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \((-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
 name="morley";{const {A,B,C,P,Q,T}=coords(src[name]);tri(P,Q,T);for(const [a,b,c,p,q] of [[A,B,C,P,T],[B,C,A,Q,P],[C,A,B,T,Q]]){const u=sub(b,a),v=sub(c,a),r=sub(p,a),s=sub(q,a);ck(angle(u,r),angle(r,s));ck(angle(r,s),angle(s,v));}}
 name="napoleon";{const {A,B,C,U,V,W}=coords(src[name]);for(const [a,b,c] of [[A,B,U],[B,C,V],[C,A,W]]){tri(a,b,c);eqpt(c,add(a,rot(sub(b,a),-Math.PI/3)));}const center=(a,b,c)=>mul(add(add(a,b),c),1/3);tri(center(A,B,U),center(B,C,V),center(C,A,W));}
 name="pompeiu";{const {A,B,P}=coords(src[name]);const C=rot(B,Math.PI/3),Q=rot(P,Math.PI/3);ck(dist(A,B),dist(B,C));ck(dist(A,C),dist(A,B));ck(dist(Q,P),dist(A,P));ck(dist(C,Q),dist(B,P));ck(angle(P,Q),Math.PI/3);}
 name="vanaubel";{const {A,B,C,D}=coords(src[name]);const centers=[[A,B],[B,C],[C,D],[D,A]].map(([a,b])=>{const j=add(a,rot(sub(b,a),-Math.PI/2)),k=add(j,sub(b,a));ck(dist(a,j),dist(a,b));ck(dot(sub(j,a),sub(b,a)));return mid(a,k)});const [u,v,w,t]=centers;ck(dist(u,w),dist(v,t));ck(dot(sub(u,w),sub(v,t)));const x=sub(w,u),y=sub(t,v),j=add(u,mul(x,cross(sub(v,u),y)/cross(x,y)));ck(cross(sub(j,v),y));ck(dot(sub(w,j),sub(v,j)));}
 name="simson";{const {A,B,C}=coords(src[name]);const O=[2.5,165/148],r=dist(O,A),P=add(O,rot([r,0],65*Math.PI/180));for(const a of [B,C,P])ck(dist(O,a),r);const D=foot(P,B,C),E=foot(P,C,A),F=foot(P,A,B);for(const [a,b,f] of [[B,C,D],[C,A,E],[A,B,F]]){ck(dot(sub(P,f),sub(b,a)));ck(cross(sub(f,a),sub(b,a)));}ck(cross(sub(D,E),sub(F,E)));}
 name="ninepoint";{const {A,B,C,O,H}=coords(src[name]);const N=mid(O,H),r=Math.sqrt(10)/2;for(const a of [A,B,C])ck(dist(O,a),2*r);for(const [a,b,c] of [[A,B,C],[B,C,A],[C,A,B]]){const F=foot(a,b,c);ck(dot(sub(H,a),sub(c,b)));ck(dist(N,F),r);ck(dist(N,mid(b,c)),r);ck(dist(N,mid(a,H)),r);}ck(dist(H,N),dist(O,N));}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max};
}
const names=["morley","napoleon","pompeiu","vanaubel","simson","ninepoint"];
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,"figures",n+".tex"),"utf8")]));
console.log(JSON.stringify(audit(src)));
