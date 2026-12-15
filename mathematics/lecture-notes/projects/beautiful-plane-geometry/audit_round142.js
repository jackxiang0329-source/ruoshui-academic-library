"use strict";
// 第142轮：数字坐标从实际图源解析；动态TikZ公式按构造独立重算。
const fs=require("node:fs"),path=require("node:path");
function audit(src){
let counts={},name="",max=0;const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+": "+x+" != "+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1};const ok=x=>ck(Number(x),1);
const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a)))),eq=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1])},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,d)=>ck(dot(sub(b,a),sub(d,c))),norm=a=>Math.hypot(...a);
const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \((-?(?:\d+(?:\.\d*)?|\.\d+))\s*,\s*(-?(?:\d+(?:\.\d*)?|\.\d+))\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
const pts=()=>parse(src[name]),inside=(p,a,b,c)=>{const t=cross(sub(b,a),sub(c,a));for(const [u,v] of [[a,b],[b,c],[c,a]])ok(cross(sub(v,u),sub(p,u))*t>0)};
name="reflection";{const {A,B,C,O,D,H,K}=pts();eq(D,mid(H,K));col(A,H,D);perp(H,K,B,C);perp(B,H,A,C);for(const v of [B,C,K])ck(d(v,O),d(A,O));}
name="gergonne";{const {A,B,C,I,G,N,D,E,F,Dp,Ep,Fp}=pts();for(const [a,b,c,t,u] of [[A,B,C,D,Dp],[B,C,A,E,Ep],[C,A,B,F,Fp]]){eq(mid(t,u),mid(b,c));eq(t,foot(I,b,c));ck(d(I,t),1.0754111);col(a,t,G);col(a,u,N);}}
name="fagnano";{const {A,B,C,D,E,F}=pts();for(const [a,b,c,t] of [[A,B,C,D],[B,C,A,E],[C,A,B,F]])eq(t,foot(a,b,c));const area=Math.abs(cross(sub(B,A),sub(C,A)))/2,R=d(A,B)*d(B,C)*d(C,A)/(4*area);ck(d(D,E)+d(E,F)+d(F,D),2*area/R);}
name="ptolemy";{const {A,B,C,D}=pts();for(const v of [A,B,C,D])ck(norm(v),2);ck(d(A,C)*d(B,D),d(A,B)*d(C,D)+d(A,D)*d(B,C));}
name="butterfly";{const {O,M,P,Q,A,B,D,X,Y}=pts(),C=[-16/13,-24/13];ok(src[name].includes("({-16/13},{-24/13})"));for(const v of [P,Q,A,B,C,D])ck(d(O,v),5);eq(M,mid(P,Q));eq(M,mid(X,Y));col(A,B,M);col(C,D,M);col(A,C,X);col(B,D,Y);col(P,Q,X);col(P,Q,Y);}
name="flag";{const {A,B,C,D,P}=pts();eq(mid(A,C),mid(B,D));perp(A,B,B,C);ck(d(A,C),d(B,D));ck(d(P,A)**2+d(P,C)**2,d(P,B)**2+d(P,D)**2);ok(Math.abs(cross(sub(C,A),sub(P,A)))>1);ok(Math.abs(cross(sub(D,B),sub(P,B)))>1);}
name="leibniz";{const {A,B,C,G,P}=pts(),v=[A,B,C],w=[1,2,1];eq(G,mul(add(add(A,mul(B,2)),C),1/4));let pair=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)pair+=w[i]*w[j]*d(v[i],v[j])**2;ck(v.reduce((s,a,i)=>s+w[i]*d(P,a)**2,0),4*d(P,G)**2+pair/4);}
name="polygonproduct";{const {O,P,V0,V1,V2,V3,V4}=pts(),v=[V0,V1,V2,V3,V4];for(let i=0;i<5;i++){ck(d(v[i],O),2.6);ck(d(v[i],v[(i+1)%5]),d(V0,V1));}const cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],z=v.reduce(a=>cm(a,P),[1,0]);ck(v.reduce((s,a)=>s*d(a,P),1),norm(sub(z,[2.6**5,0])));ck(v.slice(1).reduce((s,a)=>s*d(a,V0),1),5*2.6**4);}
name="polygonmoments";{const {O,P}=pts(),r=1.9,ds=d(O,P),v=Array.from({length:6},(_,i)=>[r*Math.cos((60*i+15)*Math.PI/180),r*Math.sin((60*i+15)*Math.PI/180)]);ok(src[name].includes("{60*\\i+15}:1.9"));for(const a of v)ck(d(O,a),r);ck(v.reduce((s,a)=>s+d(a,P)**2,0),6*(ds**2+r**2));ck(v.reduce((s,a)=>s+d(a,P)**4,0),6*(ds**4+4*ds**2*r**2+r**4));}
name="ellipsefeet";{const {O}=pts(),t=58*Math.PI/180,F=[Math.sqrt(5),0],T=[3*Math.cos(t),2*Math.sin(t)],L=add(T,[-3*Math.sin(t),2*Math.cos(t)]),H=foot(F,T,L);ok(src[name].includes("sqrt(5)")&&src[name].includes("3*cos(58)"));ck(T[0]**2/9+T[1]**2/4,1);ck(d(H,O),3);perp(F,H,T,L);col(T,L,H);}
name="ellipsedistance";{const {O,F,F2,T,H,K,Kp}=pts();eq(F2,mul(F,-1));eq(Kp,mul(K,-1));ck(norm(F)**2,1.8**2-1.1**2);ck(T[0]**2/1.8**2+T[1]**2/1.1**2,1);col(H,K,T);col(H,F,Kp);perp(H,K,F,H);perp(H,K,F2,K);ck(d(H,O),1.8);ck(d(K,O),1.8);ck(d(F,H)*d(F2,K),1.1**2);}
name="radon";{const panels=src[name].split("\\begin{scope}").slice(1);ok(panels.length===2);const {A,B,C,D,P}=parse(panels[0]);eq(P,mid(A,C));eq(P,mid(B,D));const q=parse(panels[1]);inside(q.D,q.A,q.B,q.C);}
name="helly";{const {P}=pts();const centers=[[-.65,0],[.65,0],[0,.65],[0,-.6]];for(const a of centers)ok(d(a,P)<1.25);ok(src[name].includes("\\bigcap_{i=1}^4 C_i"));ok(!src[name].includes("K_i"));}
name="caratheodory";{const {A,B,C,P,L,R}=pts();inside(P,A,B,C);eq(P,add(add(mul(A,.3),mul(B,.3)),mul(C,.4)));const v=[A,B,R,C,L];for(let i=0;i<5;i++)ok(cross(sub(v[(i+1)%5],v[i]),sub(v[(i+2)%5],v[(i+1)%5]))>0);}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max};
}
const names=["reflection","gergonne","fagnano","ptolemy","butterfly","flag","leibniz","polygonproduct","polygonmoments","ellipsefeet","ellipsedistance","radon","helly","caratheodory"];
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,"figures",n+".tex"),"utf8")]));
console.log(JSON.stringify(audit(src)));
