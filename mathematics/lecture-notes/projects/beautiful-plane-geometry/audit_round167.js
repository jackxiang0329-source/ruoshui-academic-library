'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['minkowskimixed','parallelogramtriangle','ellipsetriangle','cyclicpolygonarea'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sub=(a,b)=>a.map((v,i)=>v-b[i]),add=(a,b)=>a.map((v,i)=>v+b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},d=(a,b)=>Math.hypot(...sub(a,b)),area=p=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2,rad=x=>x*Math.PI/180,polar=(a,r=1)=>[r*Math.cos(a),r*Math.sin(a)];
const pts=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
name='minkowskimixed';{
 const p=[...src[name].matchAll(/\\fill\[[^\]]+\] ([^;]+)--cycle;/g)].map(m=>[...m[1].matchAll(/\(([-\d.]+),([-\d.]+)\)/g)].map(q=>[+q[1],+q[2]]));ck(p.length,3);const [H,L,K]=p,A=area(K);ok(A>0);for(let i=0;i<3;i++){pt(L[i],mul(K[i],2));pt(H[i],mul(K[i],3));}ck(area(L),4*A);ck(area(H),9*A);ck((area(H)-A-area(L))/2,2*A);for(const a of [.5,1,2])for(const b of [.5,1,2])for(const c of [.5,1,2])for(const d of [.5,1,2]){const M=(a*d+b*c)/2;ck(M*M-a*b*c*d,(a*d-b*c)**2/4);ok(M>=Math.sqrt(a*b*c*d)-1e-10);ck(Number(Math.abs(M*M-a*b*c*d)<1e-10),Number(a*d===b*c));}on('1:4:9','M(K,2K)=2|K|','dash dot');
}
name='parallelogramtriangle';{
 const {A,B,C,D}=pts(src[name]);pt(add(A,C),add(B,D));const S=area([A,B,C,D]);ok(S>0);for(const t of [0,.35,.5,1]){const P=add(D,mul(sub(C,D),t)),H=[P[0],A[1]];ck(area([A,B,P]),S/2);ck(dot(sub(P,H),sub(B,A)));ck(d(P,H),2.1);}ok(D[0]+.35*(C[0]-D[0])<B[0]);ok(C[0]>B[0]);on('0/.35/P','5.2/1/{P=C}','(B)--(H)','right angle=P--H--A');
 const grid=[];for(let i=0;i<=4;i++)for(let j=0;j<=4;j++)grid.push([i,j]);const full=(a,b,c)=>[0,1].some(k=>[0,4].some(e=>a[k]===e&&b[k]===e&&Math.abs(a[1-k]-b[1-k])===4&&c[k]===4-e));for(let i=0;i<grid.length;i++)for(let j=i+1;j<grid.length;j++)for(let k=j+1;k<grid.length;k++){const [a,b,c]=[grid[i],grid[j],grid[k]],D=Math.abs(cross(sub(b,a),sub(c,a)));ok(D<=16);ck(Number(D===16),Number(full(a,b,c)||full(b,c,a)||full(c,a,b)));}
}
name='ellipsetriangle';{
 const A=[0,1],B=[-Math.sqrt(3)/2,-.5],C=[Math.sqrt(3)/2,-.5],p=[A,B,C],q=p.map(([x,y])=>[3*x,2*y]),S=3*Math.sqrt(3)/4;for(const x of p)ck(dot(x,x),1);for(const [x,y] of q)ck(x*x/9+y*y/4,1);ck(d(A,B),d(B,C));ck(d(B,C),d(C,A));ck(area(p),S);ck(area(q),6*S);for(let i=0;i<3;i++)ck(dot(p[i],p[(i+1)%3]),-.5);on('{-sqrt(3)/2},-.5','{-3*sqrt(3)/2},-1','(O) ellipse (3 and 2)','120^\\circ','(3x,2y)');
 for(let i=1;i<24;i++)for(let j=1;j<24-i;j++){const g=[i,j,24-i-j].map(x=>x*Math.PI/12),v=[polar(0),polar(g[0]),polar(g[0]+g[1])],s=area(v),ratio=s/S;ck(s,2*g.reduce((a,x)=>a*Math.sin(x/2),1));ok(ratio<=Math.exp(-g.reduce((a,x)=>a+(x-2*Math.PI/3)**2,0)/8)+1e-10);ck(area(v.map(([x,y])=>[3*x,2*y])),6*s);}
}
name='cyclicpolygonarea';{
 const lists=[...src[name].matchAll(/\\foreach \\a in \{([^}]+)\}/g)].map(m=>m[1].split(',').map(Number));ck(lists.length,2);const areas=lists.map(v=>area(v.map(a=>polar(rad(a),1.25)))/1.25**2);ck(areas[0],3*Math.sqrt(3)/2);ck(areas[1],Math.sqrt(3)+.75);ck(areas[0]-areas[1],Math.sqrt(3)/2-.75);ck(areas[0]-areas[1],Math.sin(rad(60))*(1-Math.cos(rad(30))));const g=lists[1].map((a,i)=>(lists[1][(i+1)%6]-a+360)%360);ck(g[0],30);ck(g[5],90);on('\\Delta S=R^2','30^\\circ','90^\\circ');
 for(let n=3;n<=10;n++){const m=2*Math.PI/n,eps=Math.min(m,Math.PI-m)/2;for(const f of [0,.1,.25,.5,.75,.99]){const x=m+f*eps,y=m-f*eps,g=[x,y,...Array(n-2).fill(m)],S=g.reduce((s,a)=>s+Math.sin(a),0)/2,D=n*Math.sin(m)/2-S,V=g.reduce((s,a)=>s+(a-m)**2,0);ck(D,Math.sin((x+y)/2)*(1-Math.cos((x-y)/2)));ok(D>=Math.sin(eps)*V/4-1e-10);ok(D<=V/4+1e-10);}}
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
