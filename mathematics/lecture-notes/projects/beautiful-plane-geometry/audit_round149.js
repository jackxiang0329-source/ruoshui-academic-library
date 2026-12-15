"use strict";
// 第149轮：解析数字、根式、分数坐标；动态中点与相切关系独立计算。
const fs=require("node:fs"),path=require("node:path");
function audit(src){
 let counts={},name="",max=0;
 const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+": "+x+" != "+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1};
 const ok=x=>ck(Number(x),1),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1])},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),unit=a=>mul(a,1/Math.hypot(...a)),ang=(a,b)=>Math.atan2(Math.abs(cross(a,b)),dot(a,b)),area=(a,b,c)=>Math.abs(cross(sub(b,a),sub(c,a)))/2;
 const num=s=>{s=s.replace(/[{}]/g,"");const m=s.match(/^(-?)([\d.]+\*)?sqrt\(([\d.]+)\)$/);if(m)return (m[1]?-1:1)*(m[2]?Number(m[2].slice(0,-1)):1)*Math.sqrt(+m[3]);if(s.includes("/")){const [a,b]=s.split("/").map(Number);return a/b}return Number(s)};
 const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+|{[^{}]+}),([-\d.]+|{[^{}]+})\);/g)].map(m=>[m[1],[num(m[2]),num(m[3])]]));
 const pts=()=>parse(src[name]),on=(...s)=>ok(s.every(x=>src[name].includes(x))),ellipse=(p,g,a,b)=>((p[0]-g[0])/a)**2+((p[1]-g[1])/b)**2;
 function tangent(u,v,g,a,b){const e=sub(v,u),n=unit([-e[1],e[0]]);ck(Math.abs(dot(n,sub(u,g))),Math.hypot(a*n[0],b*n[1]));}
 function midEllipse(A,B,C,G){pt(G,mul(add(add(A,B),C),1/3));for(const [u,v] of [[A,B],[B,C],[C,A]]){const m=mid(u,v);ck(ellipse(m,G,2,1),1);ck(dot([ (m[0]-G[0])/4,m[1]-G[1]],sub(v,u)));tangent(u,v,G,2,1)}ck(2*Math.PI/area(A,B,C),Math.PI/(3*Math.sqrt(3)));}
 name="steinerinellipse";{const {A,B,C,G}=pts();on("$(B)!.5!(C)$","$(C)!.5!(A)$","$(A)!.5!(B)$","(G) ellipse (2 and 1)");midEllipse(A,B,C,G);}
 name="steinermax";{const {A,B,C,O}=pts();on("(O) circle (1)","(O) ellipse (.65 and .9)","=0.585");ck(d(A,B),d(B,C));ck(d(B,C),d(C,A));pt(O,mul(add(add(A,B),C),1/3));for(const [u,v] of [[A,B],[B,C],[C,A]]){tangent(u,v,O,1,1);const e=sub(v,u),n=unit([-e[1],e[0]]);ok(Math.hypot(.65*n[0],.9*n[1])<Math.abs(dot(n,sub(u,O))))}ck(.65*.9,.585);ok(.585<=1-(.65-.9)**2/4);ck(Math.PI/area(A,B,C),Math.PI/(3*Math.sqrt(3)));}
 name="steinercircum";{const {A,B,C,G}=pts();on("(G) ellipse (2 and 1)","(G) ellipse (4 and 2)","S_{\\mathrm{out}}=4S_{\\mathrm{in}}");midEllipse(A,B,C,G);for(const v of [A,B,C])ck(ellipse(v,G,4,2),1);ck(4*2/(2*1),4);ck(8*Math.PI/area(A,B,C),4*Math.PI/(3*Math.sqrt(3)));}
 name="marden";{const {A,B,C,G,P,Q}=pts();on("(G) ellipse (2 and 1)","p'(z)=3(z^2-3)");midEllipse(A,B,C,G);pt(mid(P,Q),G);ck(d(P,G)**2,3);ck(d(Q,G)**2,3);const z=[A,B,C],cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],deriv=w=>add(add(cm(sub(w,B),sub(w,C)),cm(sub(w,A),sub(w,C))),cm(sub(w,A),sub(w,B)));pt(deriv(P),[0,0]);pt(deriv(Q),[0,0]);const sq=z.reduce((s,v)=>add(s,cm(v,v)),[0,0]);pt(sq,[18,0]);}
 name="inellipseisogonal";{const {A,B,C,P,Q,Qp,T}=pts(),J=mid(Q,Qp),G=[0,0];on("$(Q)!.5!(Qp)$","right angle=Q--J--A","ellipse (1.6 and 1)");ck(d(P,G)**2,1.6**2-1);ck(d(Q,G)**2,1.6**2-1);pt(mid(P,Q),G);for(const [u,v,w] of [[A,B,C],[B,C,A],[C,A,B]]){tangent(u,v,G,1.6,1);ck(ang(sub(v,u),sub(P,u)),ang(sub(Q,u),sub(w,u)));}col(A,B,J);ck(dot(sub(Q,Qp),sub(B,A)));col(A,B,T);col(P,Qp,T);ck(ellipse(T,G,1.6,1),1);ck(d(T,P)+d(T,Q),3.2);ck(d(T,Q),d(T,Qp));ck(d(P,Qp),3.2);}
 name="brocard";{const {A,B,C,P,Q}=pts(),a=d(B,C),b=d(C,A),c=d(A,B),x=a*a,y=b*b,z=c*c,S=x*y+y*z+z*x;const w=Math.atan(4*area(A,B,C)/(x+y+z));on("(A)--(P) (B)--(P) (C)--(P)","(A)--(Q) (B)--(Q) (C)--(Q)");pt(P,mul(add(add(mul(A,x*z),mul(B,x*y)),mul(C,y*z)),1/S));pt(Q,mul(add(add(mul(A,x*y),mul(B,y*z)),mul(C,z*x)),1/S));for(const [u,v,t] of [[A,B,C],[B,C,A],[C,A,B]]){ck(ang(sub(v,u),sub(P,u)),w);ck(ang(sub(t,u),sub(Q,u)),w);ok(cross(sub(v,u),sub(P,u))>0);ok(cross(sub(v,u),sub(Q,u))>0)}ok(w>0&&w<=Math.PI/6);ok(d(P,Q)>0);}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max};
}
const names=["steinerinellipse","steinermax","steinercircum","marden","inellipseisogonal","brocard"];
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,"figures",n+".tex"),"utf8")]));
console.log(JSON.stringify(audit(src)));
