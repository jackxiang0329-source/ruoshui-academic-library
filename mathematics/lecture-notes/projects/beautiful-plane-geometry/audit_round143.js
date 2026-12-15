"use strict";
// 第143轮：从图源读取数字坐标；动态TikZ坐标按公式独立重算。
const fs=require("node:fs"),path=require("node:path");
function audit(src){
 let counts={},name="",max=0;
 const ck=(x,y=0)=>{const e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!Number.isFinite(e)||e>2e-7)throw Error(name+": "+x+" != "+y);max=Math.max(max,e);counts[name]=(counts[name]||0)+1;};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],norm=a=>Math.hypot(...a),d=(a,b)=>norm(sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},signed=(p,a,b)=>cross(sub(b,a),sub(p,a))/d(a,b),col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a)));
 const parse=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \((-?(?:\d+(?:\.\d*)?|\.\d+))\s*,\s*(-?(?:\d+(?:\.\d*)?|\.\d+))\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
 const triangle=(A,B,C)=>{const a=d(B,C),b=d(C,A),c=d(A,B),s=(a+b+c)/2,area=Math.abs(cross(sub(B,A),sub(C,A)))/2;return {a,b,c,s,area,R:a*b*c/(4*area),r:area/s,ra:area/(s-a)}};
 name="euler";{const {A,B,C,O,I,M,D}=parse(src[name]),{R,r}=triangle(A,B,C);for(const x of [A,B,C,M])ck(d(x,O),R);for(const [u,v] of [[A,B],[B,C],[C,A]])ck(Math.abs(signed(I,u,v)),r);ck(d(I,D),r);col(A,B,D);ck(dot(sub(I,D),sub(B,A)));ck(d(O,I)**2,R*(R-2*r));ck(d(M,I),d(M,B));ck(d(M,B),d(M,C));}
 name="excenter";{const {A,B,C,O}=parse(src[name]),{a,b,c,s,R,r,ra}=triangle(A,B,C);const I=mul(add(add(mul(A,a),mul(B,b)),mul(C,c)),1/(2*s)),Ia=mul(add(add(mul(A,-a),mul(B,b)),mul(C,c)),1/(2*(s-a))),M=mid(I,Ia);for(const x of [A,B,C,M])ck(d(x,O),R);for(const [u,v] of [[A,B],[B,C],[C,A]]){ck(Math.abs(signed(I,u,v)),r);ck(Math.abs(signed(Ia,u,v)),ra);}col(A,I,Ia);ck(d(M,B),d(M,C));ck(d(M,B),d(M,I));ck(d(M,I),d(M,Ia));ck(d(O,I)**2,R*(R-2*r));ck(d(O,Ia)**2,R*(R+2*ra));}
 name="feuerbach";{const panels=src[name].split("\\begin{scope}").slice(1),q=parse(panels[0]),v=parse(panels[1]),{A,B,C,N,I,T}=q,{R,r}=triangle(A,B,C);ck(d(N,I),R/2-r);ck(d(N,T),R/2);ck(d(I,T),r);col(N,I,T);for(const [u,w] of [[A,B],[B,C],[C,A]])ck(Math.abs(signed(I,u,w)),r);pt(v.N,N);const ns=[v.Ia,v.Ib,v.Ic],rs=[6,2,3],ts=[5/29,5/13,5/17];for(let i=0;i<3;i++){const U=ns[i],q=add(N,mul(sub(U,N),ts[i]));ck(d(U,N),rs[i]+R/2);ck(d(q,N),R/2);ck(d(q,U),rs[i]);for(const [u,w] of [[A,B],[B,C],[C,A]])ck(Math.abs(signed(U,u,w)),rs[i]);}}
 name="carnot";{const {A,B,C,O,D,E,F}=parse(src[name]),{R,r}=triangle(A,B,C);for(const x of [A,B,C])ck(d(O,x),R);for(const [u,v,t] of [[B,C,D],[C,A,E],[A,B,F]]){col(u,v,t);ck(dot(sub(O,t),sub(v,u)));ck(d(O,t),Math.abs(signed(O,u,v)));}const vals=[signed(O,B,C),signed(O,C,A),signed(O,A,B)];ck(vals.reduce((s,x)=>s+x,0),R+r);ck(Number(vals[0]<0&&vals[1]>0&&vals[2]>0),1);}
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max};
}
const names=["euler","excenter","feuerbach","carnot"];
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,"figures",n+".tex"),"utf8")]));
console.log(JSON.stringify(audit(src)));
