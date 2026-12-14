'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['blichfeldt','minkowski','eulerplanar','planarbound','polygontriangulation','artgallery'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sub=(a,b)=>a.map((x,i)=>x-b[i]),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],orient=(a,b,c)=>cross(sub(b,a),sub(c,a)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},pts=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]])),area=p=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2;
function graph(p,edges){const v=Object.keys(p),adj=Object.fromEntries(v.map(k=>[k,[]]));for(const [a,b] of edges){ok(a!==b&&!adj[a].includes(b));adj[a].push(b);adj[b].push(a);}for(let i=0;i<edges.length;i++)for(let j=i+1;j<edges.length;j++){const [a,b]=edges[i],[c,d]=edges[j];if(new Set([a,b,c,d]).size!==4)continue;ok(!(orient(p[a],p[b],p[c])*orient(p[a],p[b],p[d])<0&&orient(p[c],p[d],p[a])*orient(p[c],p[d],p[b])<0));}const seen=new Set(),queue=[v[0]];while(queue.length){const a=queue.pop();if(seen.has(a))continue;seen.add(a);queue.push(...adj[a]);}ck(seen.size,v.length);for(const a of v)adj[a].sort((b,c)=>Math.atan2(p[b][1]-p[a][1],p[b][0]-p[a][0])-Math.atan2(p[c][1]-p[a][1],p[c][0]-p[a][0]));const visited=new Set(),faces=[];for(const a of v)for(const b of adj[a]){if(visited.has(a+b))continue;let u=a,w=b,f=[];do{ok(!visited.has(u+w));visited.add(u+w);f.push(u);const t=adj[w][(adj[w].indexOf(u)+adj[w].length-1)%adj[w].length];u=w;w=t;}while(u!==a||w!==b);faces.push(f);}ck(visited.size,2*edges.length);ck(v.length-edges.length+faces.length,2);return faces;}
const cycle=s=>[...s].map((a,i)=>a+s[(i+1)%s.length]);
name='blichfeldt';{
 const {X,Y}=pts(src[name]);pt(sub(Y,X),[2,1]);for(const [x,y] of [X,Y])ok(x>=1&&x<=4&&y>=1&&y<=3);pt(X,[Y[0]-2,Y[1]-1]);ok(X.every(x=>x>=1&&x<2));ok(Y[0]>=3&&Y[0]<4&&Y[1]>=2&&Y[1]<3);ck((4-1)*(3-1),6);ck((2-1)**2,1);for(const u of [[.13,.4],[.3,.4],[.99,.99]]){let n=0;for(let i=0;i<5;i++)for(let j=0;j<4;j++)if(i+u[0]>=1&&i+u[0]<=4&&j+u[1]>=1&&j+u[1]<=3)n++;ck(n,6);}on('(1,1) rectangle (4,3)','(3,2) rectangle (4,3)','|S|=6>1=|F|');
}
name='minkowski';{
 for(const [r,A,b,i] of [[.8,2.56,0,1],[1,4,8,1],[1.2,5.76,0,9]]){ck(4*r*r,A);let B=0,I=0;for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++){const m=Math.max(Math.abs(x),Math.abs(y));if(m===r)B++;if(m<r)I++;}ck(B,b);ck(I,i);}const m=src[name].match(/\\foreach \\i\/\\j in \{([^}]+)\}/)[1].split(',').map(x=>x.split('/').map(Number));ck(m.length,8);ck(new Set(m.map(String)).size,8);for(const [x,y] of m)ck(Math.max(Math.abs(x),Math.abs(y)),1);on('(-.8,-.8) rectangle (.8,.8)','(-1.2,-1.2) rectangle (1.2,1.2)','2.56<4','5.76>4');
}
name='eulerplanar';{
 const p=pts(src[name]),edges=[...cycle('ABCD'),'PA','PB','PC','PD'];const f=graph(p,edges);ck(f.length,5);ck(f.filter(x=>x.length===3).length,4);ck(f.filter(x=>x.length===4).length,1);const g=graph(p,edges.filter(x=>x!=='PC'));ck(g.length,4);ck(g.filter(x=>x.length===3).length,2);ck(g.filter(x=>x.length===4).length,2);on('(A)--(B)--(C)--(D)--cycle (P)--(A) (P)--(B) (P)--(D)','(P)--(C)','5-7+4=2');
}
name='planarbound';{
 const p=pts(src[name]),e=[...cycle('ABC'),'PA','PB','PC'],f=graph(p,e);ck(f.length,4);ok(f.every(x=>x.length===3));ck(e.length,3*Object.keys(p).length-6);ck(3*f.length,2*e.length);const q={A:[0,0],B:[2.6,0],C:[2.6,2.6],D:[0,2.6],a:[.75,.75],b:[1.85,.75],c:[1.85,1.85],d:[.75,1.85]},z=[...cycle('ABCD'),...cycle('abcd'),'Aa','Bb','Cc','Dd'],g=graph(q,z);ck(g.length,6);ok(g.every(x=>x.length===4));ck(z.length,2*Object.keys(q).length-4);ck(4*g.length,2*z.length);const col=new Set(['A','C','b','d']);for(const [a,b] of z)ok(col.has(a)!==col.has(b));on('0/0,2.6/2.6,1.85/.75,.75/1.85','2.6/0,0/2.6,.75/.75,1.85/1.85','3F=2E','4F=2E');
}
function triangulation(){const p=pts(src[name]),v='ABCDE',tri=['ABD','BCD','ADE'],e=[...cycle(v),'AD','BD'],f=graph(p,e);ck(f.length,4);ck(f.filter(x=>x.length===3).length,3);ck(f.filter(x=>x.length===5).length,1);const a=area([...v].map(k=>p[k]));ck(tri.reduce((s,t)=>s+area([...t].map(k=>p[k])),0),a);for(const t of tri)ok(area([...t].map(k=>p[k]))>0);ok(orient(p.C,p.D,p.E)<0);ck(tri.length,v.length-2);ck(e.length-v.length,2);return {p,tri,e};}
name='polygontriangulation';{triangulation();on('(A)--(D) (B)--(D)','n=5,\\quad e=2,\\quad T=n-2=3');}
name='artgallery';{
 const {p,tri,e}=triangulation(),colors={A:0,C:0,B:1,E:1,D:2};for(const [a,b] of e)ok(colors[a]!==colors[b]);for(const t of tri){ck(new Set([...t].map(x=>colors[x])).size,3);ok(t.includes('D'));}ck(Object.values(colors).filter(x=>x===2).length,Math.floor(5/3));on('A/below left,C/above right','B/below right,E/above left','守卫 $D$','1=\\lfloor5/3\\rfloor');
 // Each point sampled in a triangle lies on a segment from D contained in that triangle by convexity.
 for(const t of tri){const [a,b,c]=[...t].map(k=>p[k]);const sign=Math.sign(orient(a,b,c));for(let i=0;i<=4;i++)for(let j=0;j<=4-i;j++){const x=a.map((v,k)=>(i*v+j*b[k]+(4-i-j)*c[k])/4),m=x.map((v,k)=>(v+p.D[k])/2);for(const y of [x,m])ok([orient(a,b,y),orient(b,c,y),orient(c,a,y)].every(v=>v*sign>=-1e-9));}}
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
