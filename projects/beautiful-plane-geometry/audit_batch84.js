// 第84轮：按实际 Git blob、共享样式、单页编译记录核验现行图源证据。
function reconcile(current,style,records){
 const seen=new Map(),invalid=[];
 for(const {round,manifest} of records){
  if(!Array.isArray(manifest.figures))throw Error("清单缺少 figures: "+round);
  for(const f of manifest.figures){
   if(typeof f.slug!=="string"||!/^[A-Za-z0-9_-]+$/.test(f.slug))throw Error("非法图名: "+round);
   if(f.status!=="compiled"||f.pages!==1)continue;
   if(!/^[a-f0-9]{40}$/.test(f.blob||"")||!/^[a-f0-9]{40}$/.test(manifest.style_blob||"")){invalid.push({round,slug:f.slug});continue;}
   const list=seen.get(f.slug)||[];list.push({round,blob:f.blob,style:manifest.style_blob,visual:!!(f.visual_review||f.visual_review_in_round60)});seen.set(f.slug,list);
  }
 }
 const rows=[];
 for(const [slug,blob] of Object.entries(current).sort((a,b)=>a[0].localeCompare(b[0]))){
  const all=seen.get(slug)||[],matching=all.filter(x=>x.blob===blob&&x.style===style);
  rows.push({slug,blob,status:matching.length?"matched":all.length?"stale":"no_evidence",rounds:[...new Set(matching.map(x=>x.round))].sort((a,b)=>a-b),reported_visual_review:matching.some(x=>x.visual)});
 }
 const matched=rows.filter(x=>x.status==="matched").length;
 return {total:rows.length,matched,stale:rows.filter(x=>x.status==="stale").length,no_evidence:rows.filter(x=>x.status==="no_evidence").length,reported_visual_review:rows.filter(x=>x.reported_visual_review).length,invalid,archived:[...seen.keys()].filter(x=>!Object.hasOwn(current,x)).sort(),rows};
}
function selftest(){
 const a="a".repeat(40),b="b".repeat(40),c="c".repeat(40),d="d".repeat(40),f=(slug,blob,extra={})=>({slug,blob,pages:1,status:"compiled",...extra});
 const records=[{round:60,manifest:{style_blob:a,figures:[f("good",b),f("good",b,{visual_review:"contact_sheet"}),f("changed",b),f("removed",c),f("failed",b,{status:"failed"}),f("badpage",b,{pages:2}),f("invalid","wrong")]}},{round:61,manifest:{style_blob:c,figures:[f("style",b)]}},{round:62,manifest:{style_blob:a,figures:[f("good",b)]}}];
 const x=reconcile({good:b,changed:d,style:b,none:b,failed:b,badpage:b,invalid:b},a,records);
 const assertions=[x.total===7,x.matched===1,x.stale===2,x.no_evidence===4,x.reported_visual_review===1,x.invalid.length===1,x.archived.length===1,x.archived[0]==="removed",JSON.stringify(x.rows.find(r=>r.slug==="good").rounds)==="[60,62]",x.rows.find(r=>r.slug==="style").status==="stale",x.rows.find(r=>r.slug==="badpage").status==="no_evidence"];
 if(assertions.some(v=>!v))throw Error("编译证据回归失败");return assertions.length;
}

const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
function blob(file){const data=fs.readFileSync(file);return crypto.createHash("sha1").update(Buffer.from("blob "+data.length+"\0")).update(data).digest("hex");}
console.log("证据匹配自检："+selftest()+" 项通过。");
if(!process.argv.includes("--self-test")){
 const root=__dirname,dir=path.join(root,"figures"),catalog=JSON.parse(fs.readFileSync(path.join(root,"catalog.json"),"utf8"));
 const names=fs.readdirSync(dir).filter(x=>x.endsWith(".tex")).map(x=>x.slice(0,-4)).sort();
 const registered=catalog.filter(x=>x.figure).map(x=>x.slug).sort();
 if(names.length!==300||JSON.stringify(names)!==JSON.stringify(registered))throw Error("图源目录与目录登记不一致");
 const records=fs.readdirSync(root).map(file=>({file,match:/^figure-audit-round(\d+)\.json$/.exec(file)})).filter(x=>x.match&&Number(x.match[1])>=60).map(x=>({round:Number(x.match[1]),manifest:JSON.parse(fs.readFileSync(path.join(root,x.file),"utf8"))}));
 const required=[60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79,80,82,83];
 for(const r of required)if(!records.some(x=>x.round===r))throw Error("缺少历史清单："+r);
 const result=reconcile(Object.fromEntries(names.map(s=>[s,blob(path.join(dir,s+".tex"))])),blob(path.join(root,"figure-style.tex")),records);
 const {rows,...summary}=result;
 console.log(JSON.stringify(summary,null,2));
 const out=process.argv.indexOf("--report");if(out>=0){if(!process.argv[out+1])throw Error("--report 需要文件名");fs.writeFileSync(process.argv[out+1],JSON.stringify(result,null,2)+"\n");}
 if(process.argv.includes("--require-all")&&(result.matched!==result.total||result.invalid.length))process.exitCode=1;
}
