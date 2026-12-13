"use strict";
// 第144轮：数字坐标、分数坐标及显式圆参数直接解析；动态构型按公式重算。
const fs=require("node:fs"),path=require("node:path");
function audit(src){
 let counts={},name="",max=0;
 const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+": "+x+" != "+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1;};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1])},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,d)=>ck(dot(sub(b,a),sub(d,c)));
 const num=s=>{s=s.trim().replace(/[{}]/g,"");if(s.includes("/")){const [a,b]=s.split("/").map(Number);return a/b}return Number(s)};
 const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([\d.{}\/-]+),([\d.{}\/-]+)\);/g)].map(m=>[m[1],[num(m[2]),num(m[3])]]));
 const circles=s=>[...s.matchAll(/\\draw\[[^\]]+\] \(([-\d.]+),([-\d.]+)\) circle \(([\d.]+)\);/g)].map(m=>[[+m[1],+m[2]],+m[3]]);
 const on=(pts,c)=>{for(const x of pts)ck(d(x,c[0]),c[1])};
 name="droz";{const q=parse(src[name]),{A,B,C,H}=q;perp(A,H,B,C);perp(B,H,A,C);perp(C,H,A,B);perp(H,q.X0,H,q.Y0);for(const i of [0,1,2]){const [a,b]=[[B,C],[C,A],[A,B]][i];col(a,b,q["X"+i]);col(a,b,q["Y"+i]);col(H,q.X0,q["X"+i]);col(H,q.Y0,q["Y"+i]);}const m=[0,1,2].map(i=>mid(q["X"+i],q["Y"+i]));col(...m);ck(Number(src[name].includes(String.raw`($(X\i)!.5!(Y\i)$)`)),1);}
 name="miquel";{const {A,B,C,D,E,F,M}=parse(src[name]),c=circles(src[name]);col(B,C,D);col(C,A,E);col(A,B,F);ck(c.length,3);for(const [i,ps] of [[0,[A,E,F,M]],[1,[B,F,D,M]],[2,[C,D,E,M]]])on(ps,c[i]);}
 name="miquel4";{const {P12,P13,P14,P23,P24,P34,M}=parse(src[name]),c=circles(src[name]);ck(c.length,4);for(const [a,b,x] of [[P12,P13,P14],[P12,P23,P24],[P13,P23,P34],[P14,P24,P34]]){col(a,b,x);ck(Number(Math.abs(cross(sub(b,a),sub(M,a)))>1e-4),1)}for(const [i,ps] of [[0,[P12,P13,P23,M]],[1,[P12,P14,P24,M]],[2,[P13,P14,P34,M]],[3,[P23,P24,P34,M]]])on(ps,c[i]);}
 name="johnson";{const {P,U}=parse(src[name]),polar=(angle,r)=>[r*Math.cos(angle*Math.PI/180),r*Math.sin(angle*Math.PI/180)];const V=polar(105,2),W=polar(230,2),X=add(U,V),Y=add(V,W),Z=add(W,U),Q=add(add(U,V),W);ck(Number(src[name].includes("(105:2)")&&src[name].includes("(230:2)")),1);for(const t of [U,V,W])ck(d(t,P),2);for(const [t,a,b] of [[X,U,V],[Y,V,W],[Z,W,U]]){ck(d(t,a),2);ck(d(t,b),2);ck(d(t,Q),2)}for(const [a,b] of [[X,Y],[Y,Z],[Z,X]])ck(Number(d(a,b)>0),1);}
 name="monge";{const {O1,O2,O3,S1,S2,S3}=parse(src[name]),o=[O1,O2,O3],r=[.45,1.15,-.75];for(const [i,j,s] of [[0,1,S1],[1,2,S2],[2,0,S3]]){const t=mul(sub(mul(o[j],r[i]),mul(o[i],r[j])),1/(r[i]-r[j]));pt(s,t);ck(d(s,o[i])/d(s,o[j]),Math.abs(r[i]/r[j]));col(o[i],o[j],s);}col(S1,S2,S3);}
 name="radical";{const {X,O1,O2,O3}=parse(src[name]),o=[O1,O2,O3],r2=[1.9,1.1,1.55],power=(x,i)=>d(x,o[i])**2-r2[i];for(const [i,j,a,b] of [[0,1,[.2,-1.65],[.2,2.82]],[1,2,[-1.8,-14/15],[2.2,26/15]],[0,2,[-1.8,26/15],[2.2,-14/15]]]){for(const x of [X,a,b])ck(power(x,i),power(x,j));col(a,b,X);perp(a,b,o[i],o[j]);}}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max};
}
const names=["droz","miquel","miquel4","johnson","monge","radical"];
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,"figures",n+".tex"),"utf8")]));
console.log(JSON.stringify(audit(src)));
