// 第80轮：仿射关系、彩色凸包、最近点投影及显式引用图审计。
function audit(){
 let n=0,radon=0,general=0,colored=0,projection=0,certificates=0;
 const ck=b=>{if(!b)throw Error("断言失败："+(n+1));n++};
 const pts=[];for(let x=-1n;x<=1n;x++)for(let y=-1n;y<=1n;y++)pts.push([x,y]);
 const sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],area=(a,b,c)=>cross(sub(b,a),sub(c,a)),eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const origin=[0n,0n];
 function contains(P){
  if(P.some(p=>eq(p,origin)))return true;
  for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(cross(P[i],P[j])===0n&&dot(P[i],P[j])<=0n)return true;
  for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)for(let k=j+1;k<P.length;k++){
   const a=cross(P[i],P[j]),b=cross(P[j],P[k]),c=cross(P[k],P[i]);
   if(a+b+c!==0n&&((a>=0n&&b>=0n&&c>=0n)||(a<=0n&&b<=0n&&c<=0n)))return true;
  }
  return false;
 }
 for(const a of pts)for(const b of pts)for(const c of pts)for(const d of pts){
  const P=[a,b,c,d];let L=P.map((_,i)=>{const [x,y,z]=P.filter((_,j)=>i!==j);return (i%2?-1n:1n)*area(x,y,z)});
  if(L.every(x=>x===0n)){
   let pair=null;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(eq(P[i],P[j]))pair=[i,j];
   L=[0n,0n,0n,0n];if(pair){L[pair[0]]=1n;L[pair[1]]=-1n}
   else{const axis=P.some(x=>x[0]!==P[0][0])?0:1;const I=[0,1,2,3].sort((i,j)=>Number(P[i][axis]-P[j][axis]));const [i,j,k]=I;
    L[i]=P[k][axis]-P[j][axis];L[j]=-(P[k][axis]-P[i][axis]);L[k]=P[j][axis]-P[i][axis];
   }
  }
  ck(L.some(x=>x>0n)&&L.some(x=>x<0n));ck(L.reduce((s,x)=>s+x,0n)===0n);
  for(let j=0;j<2;j++)ck(P.reduce((s,p,i)=>s+L[i]*p[j],0n)===0n);
  if(L.every(x=>x!==0n)&&P.every((_,i)=>{const [a,b,c]=P.filter((_,j)=>j!==i);return area(a,b,c)!==0n})){
   const positive=L.filter(x=>x>0n).length;ck(positive===1||positive===2||positive===3);general++;
  }
  // 消去至少一个正权重，保持重心与总权重。
  for(const W of [[1n,1n,1n,1n],[1n,2n,3n,4n],[4n,3n,2n,1n]]){
   const I=[0,1,2,3].filter(i=>L[i]>0n).reduce((i,j)=>W[i]*L[j]<=W[j]*L[i]?i:j);
   const V=W.map((w,j)=>w*L[I]-W[I]*L[j]);
   ck(V.every(x=>x>=0n)&&V.some(x=>x===0n));
   ck(V.reduce((s,x)=>s+x,0n)===L[I]*W.reduce((s,x)=>s+x,0n));
   for(let j=0;j<2;j++)ck(P.reduce((s,p,i)=>s+V[i]*p[j],0n)===L[I]*P.reduce((s,p,i)=>s+W[i]*p[j],0n));
   certificates++;
  }radon++;
 }
 const sets=[];for(let mask=1;mask<512;mask++){const P=pts.filter((_,i)=>mask&(1<<i));if(P.length<=3&&contains(P)&&P.every((_,i)=>!contains(P.filter((_,j)=>i!==j))))sets.push(P)}
 for(const A of sets)for(const B of sets)for(const C of sets){ck(A.some(a=>B.some(b=>C.some(c=>contains([a,b,c])))));colored++}
 // 在矩形上精确投影：整数坐标，检查变分不等式和牢固非扩张性。
 const clamp=(x,l,h)=>x<l?l:x>h?h:x;
 const Q=[];for(let x=-4n;x<=4n;x++)for(let y=-4n;y<=4n;y++)Q.push([x,y]);
 for(let a=1n;a<=3n;a++)for(let b=1n;b<=3n;b++){
  const proj=([x,y])=>[clamp(x,-a,a),clamp(y,-b,b)];
  for(const x of Q)for(const y of Q){
   const p=proj(x),q=proj(y),v=sub(p,q),w=sub(x,y);
   ck(dot(v,v)<=dot(v,w));
   ck(dot(sub(x,p),sub(q,p))<=0n);
   ck(dot(sub(y,q),sub(p,q))<=0n);
   projection++;
  }
 }
 return {assertions:n,radon,general,certificates,colored,minimalColorSets:sets.length,projection};
}
function graphAudit(s){
 const entries=[...s.matchAll(/\\GeoEntry\{(\d{3})\}\{([^}]+)\}/g)];
 if(entries.length!==300||new Set(entries.map(e=>e[1])).size!==300||new Set(entries.map(e=>e[2])).size!==300)throw Error("条目编号或标题异常");
 const graph=Object.fromEntries(entries.map((e,i)=>[e[1],[...new Set([...s.slice(e.index,entries[i+1]?.index??s.length).matchAll(/\\GeoRef\{(\d{3})\}/g)].map(x=>x[1]))].sort()]));
 const seen=new Set(),active=new Set(),order=[];
 function visit(k){if(!Object.hasOwn(graph,k))throw Error("悬空引用："+k);if(active.has(k))throw Error("循环引用："+k);if(seen.has(k))return;active.add(k);for(const v of graph[k])visit(v);active.delete(k);seen.add(k);order.push(k)}
 for(const k of Object.keys(graph))visit(k);
 return {entries:entries.length,edges:Object.values(graph).flat().length,missing:0,cycles:0,duplicateTitles:0,order,graph};
}
const fs=require('node:fs');const path=require('node:path');
console.log(audit());
const g=graphAudit(fs.readFileSync(path.join(__dirname,'main.tex'),'utf8'));console.log({entries:g.entries,edges:g.edges,missing:g.missing,cycles:g.cycles,duplicateTitles:g.duplicateTitles});
