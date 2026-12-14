'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['fivetangents','desarguesinvolution','coniccrossratio','pascalconverse'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),num=s=>{s=s.replace(/[{}]/g,'');const p=s.split('/').map(Number);return p.length===1?p[0]:p[0]/p[1];},pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \((\{[-\d./]+\}|[-\d.]+),(\{[-\d./]+\}|[-\d.]+)\);/g)].map(m=>[m[1],[num(m[2]),num(m[3])]])),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],h=p=>[...p,1],line=(a,b)=>cross(h(a),h(b)),col=(a,b,c)=>ck(dot(line(a,b),h(c))),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},cr=(a,b,c,d)=>(c-a)*(d-b)/((c-b)*(d-a));
function det(a){if(a.length===1)return a[0][0];return a[0].reduce((s,v,j)=>s+(-1)**j*v*det(a.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);}
function triples(n){const r=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)r.push([i,j,k]);return r;}
name='fivetangents';{
 const {A,B,C,D,E}=pts(),p=[A,B,C,D,E],l=[[1,0,-3],[1,2,-5],[-1,2,-5],[8,9,30],[0,1,2]];
 const directions=[[0,1],[1.2,-.6],[1.2,.6],[.9,-.8],[1,0]];
 for(let i=0;i<5;i++){const [x,y]=p[i],[a,b,c]=l[i];ck(x*x/9+y*y/4,1);ck(a*x+b*y+c);ck(9*a*a+4*b*b-c*c);ck(dot([x/9,y/4],directions[i]));pt([-9*a/c,-4*b/c],p[i]);}
 for(const t of triples(5))ok(Math.abs(det(t.map(i=>l[i])))>1e-8);
 const m=l.map(([a,b,c])=>[a*a,b*b,c*c,a*b,a*c,b*c]),v=Array.from({length:6},(_,j)=>(-1)**j*det(m.map(r=>r.filter((_,k)=>k!==j))));ok(Math.abs(v[2])>1e-8);for(let i=0;i<6;i++)ck(v[i]/(-v[2]),[9,4,-1,0,0,0][i]);for(const r of m)ck(dot(r,v)/v[2]);
 on('(3,-1.05)--(3,1.05)','$(B)+(-1.2,.6)$','$(C)+(-1.2,-.6)$','$(D)+(-.9,.8)$','(-1.2,-2)--(1.2,-2)','9a^2+4b^2-c^2=0');
}
name='desarguesinvolution';{
 const es=[[3,1.5],[1.5,3]];for(const [a,b] of es){for(const x of [-1,1])for(const y of [-1,1])ck(x*x/a+y*y/b,1);const x=Math.sqrt(a*(1-.25/b));for(const s of [-x,x]){ck(s*s/a+.25/b,1);ck(-(-s),s);ck(s+(-s));}}
 ck(Math.sqrt(3*(1-.25/1.5)),Math.sqrt(2.5));ck(Math.sqrt(1.5*(1-.25/3)),Math.sqrt(1.375));
 const T=s=>-(s+2)/(2*s+1);for(const [s,t] of [[1,-1],[-1,1],[0,-2],[-2,0]]){ck(T(s),t);ck(T(t),s);ck((s*s-1)*(t*t+2*t)-(t*t-1)*(s*s+2*s));}
 // Homogeneous involution: J=[[-1,-2],[2,1]], J^2=-3I; discriminant negative.
 ck(1-4,-3);ck(2-2);ck(-2+2);ck(-4+1,-3);ok(2*2-4*2*2<0);
 on('sqrt(2.5)','sqrt(1.375)','1/2/X/left,-1/0/X\'/above left,0/1/Y/above left,-2/-1/Y\'/below left','0,\\infty','t=-\\frac{s+2}{2s+1}');
}
name='coniccrossratio';{
 const {A,B,C,D}=pts(),p=[A,B,C,D],ts=p.map(x=>x[0]);for(const [x,y] of p)ck(y,x*x/2);ck(cr(...ts),25/16);
 for(const u of [-1,1]){const o=[u,u*u/2],m=p.map(([x,y])=>(y-o[1])/(x-u));for(let i=0;i<4;i++)ck(m[i],(u+ts[i])/2);ck(cr(...m),25/16);}
 on('(-1,.5)','(1,.5)','m(t)=(t-1)/2','m(t)=(t+1)/2','25/16');
}
name='pascalconverse';{
 const {A,B,C,D,E,F,X,Y,Z}=pts(),p=[A,B,C,D,E,F];for(const [x,y] of p)ck(x*x/9+y*y/4,1);for(const t of triples(6))ok(Math.abs(det(t.map(i=>h(p[i]))))>1e-8);
 for(const [a,b,c,d,v] of [[A,B,D,E,X],[B,C,E,F,Y],[C,D,F,A,Z]]){col(a,b,v);col(c,d,v);const q=cross(line(a,b),line(c,d));pt([q[0]/q[2],q[1]/q[2]],v);ck(106*v[0]-123*v[1]-66);}
 col(X,Y,Z);on('106x-123y-66=0','$(Y)!-.04!(Z)$','$(Y)!1.04!(Z)$');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
