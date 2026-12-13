"use strict";
// 第145轮：从图源解析数字、分数坐标，动态构型按图源公式独立重算。
const fs=require("node:fs"),path=require("node:path");
function audit(src){
 let counts={},name="",max=0;
 const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+": "+x+" != "+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1};
 const ok=x=>ck(Number(x),1),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1])},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,d)=>ck(dot(sub(b,a),sub(d,c))),foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a))));
 const num=s=>{s=s.trim().replace(/[{}]/g,"");if(s.includes("/")){const [a,b]=s.split("/").map(Number);return a/b}return Number(s)};
 const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([\d.{}\/-]+),([\d.{}\/-]+)\);/g)].map(m=>[m[1],[num(m[2]),num(m[3])]]));
 const pts=()=>parse(src[name]);
 name="orthologic";{const {A,B,C,U,V,W,P,Q}=pts();for(const [a,b,c,t] of [[A,V,W,P],[B,W,U,P],[C,U,V,P],[U,B,C,Q],[V,C,A,Q],[W,A,B,Q]])perp(t,a,b,c);ok(Math.abs(cross(sub(B,A),sub(C,A)))>0);ok(Math.abs(cross(sub(V,U),sub(W,U)))>0);}
 name="newton";{const {P12,P13,P14,P23,P24,P34}=pts();for(const [a,b,c] of [[P12,P13,P14],[P12,P23,P24],[P13,P23,P34],[P14,P24,P34]])col(a,b,c);const m=[mid(P12,P34),mid(P13,P24),mid(P14,P23)];col(...m);ok(d(m[0],m[1])>0);ok(src[name].includes("$(P12)!.5!(P34)$")&&src[name].includes("$(P13)!.5!(P24)$")&&src[name].includes("$(P14)!.5!(P23)$"));}
 name="pappus";{const {A,B,C,U,V,W,X,Y,Z}=pts();col(A,B,C);col(U,V,W);for(const [a,b,c,e,t] of [[A,V,U,B,X],[A,W,U,C,Y],[B,W,V,C,Z]]){col(a,b,t);col(c,e,t)}col(X,Y,Z);ok(d(X,Y)>0&&d(Y,Z)>0&&d(Z,X)>0);}
 name="desargues";{const {O,A,B,C,X,Y,Z}=pts(),[U,V,W]=[A,B,C].map((a,i)=>add(O,mul(sub(a,O),[1.5,.75,1.1][i])));ok(["$(O)!1.5!(A)$","$(O)!.75!(B)$","$(O)!1.1!(C)$"].every(s=>src[name].includes(s)));for(const [a,b] of [[A,U],[B,V],[C,W]])col(O,a,b);for(const [a,b,c,e,t] of [[A,B,U,V,X],[B,C,V,W,Y],[C,A,W,U,Z]]){col(a,b,t);col(c,e,t)}col(X,Y,Z);}
 name="pascal";{const {A,B,C,D,E,F,X,Y,Z}=pts();for(const p of [A,B,C,D,E,F])ck(p[1],.42*p[0]**2);for(const [a,b,c,e,t] of [[A,B,D,E,X],[B,C,E,F,Y],[C,D,F,A,Z]]){col(a,b,t);col(c,e,t)}col(X,Y,Z);}
 name="brianchon";{const q=pts(),{O,P}=q;for(let i=1;i<=6;i++){const T=q["T"+i],V=q["V"+i],W=q["V"+(i===1?6:i-1)];ck(d(O,T),1);col(V,W,T);perp(O,T,V,W)}for(let i=1;i<=3;i++)col(q["V"+i],q["V"+(i+3)],P);}
 name="orthopole";{const {A,B,C,U,V,W,Q,U2,V2,W2,Q2}=pts();for(const [a,b,c] of [[A,U,U2],[B,V,V2],[C,W,W2]]){ck(a[0],b[0]);ck(a[0],c[0]);ck(b[1],-1);ck(c[1],-2)}for(const [a,b,c,e] of [[U,U2,B,C],[V,V2,C,A],[W,W2,A,B]]){perp(a,Q,c,e);perp(b,Q2,c,e)}pt(sub(Q,Q2),[0,1]);ck(d(Q,Q2),1);}
 name="isogonal";{const {A,B,C,P,Q}=pts(),M=mid(P,Q),r=Math.sqrt(724.741/462.4);for(const [a,b,c] of [[A,B,C],[B,C,A],[C,A,B]]){const u=mul(sub(b,a),1/d(a,b)),v=mul(sub(c,a),1/d(a,c));ck(dot(sub(P,a),u)*dot(sub(Q,a),u),dot(sub(P,a),v)*dot(sub(Q,a),v));for(const t of [P,Q]){const x=foot(t,a,b);perp(t,x,a,b);ck(d(x,M),r)}}}
 name="inversion";{const {O,P,Q,U,V}=pts();for(const [a,b] of [[P,U],[Q,V]]){col(O,a,b);ck(d(O,a)*d(O,b),4);ok(dot(sub(a,O),sub(b,O))>0)}ck(d(U,V),4*d(P,Q)/(d(O,P)*d(O,Q)));ck(d(O,U)/d(O,Q),d(O,V)/d(O,P));ok(src[name].includes("$(U)!.5!(V)$")&&src[name].includes("$(P)!.5!(Q)$"));}
 name="ford";{const match=src[name].match(/\\foreach \\p\/\\q in \{([^}]+)\}/);const f=match[1].split(",").map(s=>s.split("/").map(Number));ck(f.length,5);const circles=f.map(([p,q])=>({p,q,r:1/(2*q*q),c:[p/q,1/(2*q*q)]}));for(let i=0;i<f.length;i++)for(let j=i+1;j<f.length;j++){const a=circles[i],b=circles[j],det=a.p*b.q-b.p*a.q,res=d(a.c,b.c)**2-(a.r+b.r)**2;ck(res,(det**2-1)/(a.q*b.q)**2);ok(res>=-1e-12);ok((Math.abs(det)===1)===(Math.abs(res)<1e-12));}for(const [i,j,t] of [[0,2,[.4,.2]],[2,4,[.6,.2]],[0,4,[.5,.5]]]){ck(d(circles[i].c,t),circles[i].r);ck(d(circles[j].c,t),circles[j].r)}ok(src[name].includes("{.4/.2,.6/.2,.5/.5}"));}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max};
}
const names=["orthologic","newton","pappus","desargues","pascal","brianchon","orthopole","isogonal","inversion","ford"];
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,"figures",n+".tex"),"utf8")]));
console.log(JSON.stringify(audit(src)));
