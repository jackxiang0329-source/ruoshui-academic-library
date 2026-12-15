// 第81轮：正文、目录、索引、依赖和配图归属的结构复核。
function audit(s,c,ch,d){
 const ck=(x,k)=>{if(!x)throw Error(k)},eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const es=[...s.matchAll(/\\GeoEntry\{(\d{3})\}\{([^}]+)\}/g)];
 ck(c.length===300&&es.length===300,"条目数");ck(eq(c.map(x=>x.id),Array.from({length:300},(_,i)=>String(i+1).padStart(3,"0"))),"编号");
 for(const k of ["slug","name"])ck(new Set(c.map(x=>x[k])).size===300,k);
 ck(eq(es.map(e=>[e[1],e[2]]),[...c].sort((a,b)=>a.order-b.order).map(x=>[x.id,x.name])),"目录");
 ck(eq(es.map(e=>e[1]),ch.flatMap(x=>x.ids)),"章节顺序");ck(eq([...s.matchAll(/\\chapter\{([^}]+)\}/g)].map(x=>x[1]),ch.map(x=>x.title))&&ch.length===15,"章节");
 ck(eq([...s.matchAll(/\\GeoIndexItem\{(\d{3})\}\{([^}]+)\}/g)].map(x=>[x[1],x[2]]),c.map(x=>[x.id,x.name])),"索引");
 const figures=[];let refs=0;
 for(let i=0;i<es.length;i++){const e=es[i],b=s.slice(e.index,es[i+1]?.index??s.indexOf("\\backmatter")),x=c.find(x=>x.id===e[1]),r=[...new Set([...b.matchAll(/\\GeoRef\{(\d{3})\}/g)].map(x=>x[1]))].sort();
 ck(eq(r,d[e[1]])&&eq(r,x.explicit_references),"引用 "+e[1]);ck(r.every(k=>k!==e[1]&&c.some(x=>x.id===k)),"引用目标 "+e[1]);refs+=r.length;
 const f=[...b.matchAll(/\\GeoFigure\{([^}]+)\}/g)].map(x=>x[1]);ck(eq(f,[x.slug])&&x.figure===true,"配图 "+e[1]);figures.push(...f);
 ck((b.match(/\\begin\{proof\}/g)||[]).length===1&&(b.match(/\\end\{proof\}/g)||[]).length===1&&b.includes("\\textbf{定理。}"),"证明 "+e[1]);ck(!/第\s*\d{1,3}\s*条/.test(b),"裸编号 "+e[1]);ck(s.slice(0,e.index).split("\\chapter{").length-1===x.chapter&&i+1===x.order,"归属 "+e[1]);}
 const active=new Set(),done=new Set();function visit(k){ck(!active.has(k),"循环 "+k);if(done.has(k))return;active.add(k);for(const j of d[k])visit(j);active.delete(k);done.add(k)}for(const x of c)visit(x.id);
 const stack=[];for(const [,op,env] of s.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(op==="begin")stack.push(env);else ck(stack.pop()===env,"环境 "+env)}ck(stack.length===0,"环境闭合");
 return {entries:es.length,chapters:ch.length,figures:figures.length,uniqueFigures:new Set(figures).size,edges:refs,cycles:0,missingReferences:0,figuresList:figures};
}
const fs=require('node:fs'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const g=audit(read('main.tex'),JSON.parse(read('catalog.json')),JSON.parse(read('chapter-index.json')),JSON.parse(read('dependency-index.json')));
const names=fs.readdirSync(path.join(__dirname,'figures')).filter(f=>f.endsWith('.tex')).map(f=>f.slice(0,-4)).sort();
if(JSON.stringify(names)!==JSON.stringify([...g.figuresList].sort()))throw Error('实际图源目录不一致');
for(const n of names){const s=read('figures/'+n+'.tex');if((s.match(/\\begin\{tikzpicture\}/g)||[]).length!==1||(s.match(/\\end\{tikzpicture\}/g)||[]).length!==1)throw Error(n+' 图环境异常');}
delete g.figuresList;console.log(g);
