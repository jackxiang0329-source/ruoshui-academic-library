// 百年数学静态质检；不检查数学真实性、史实或实际LaTeX编译。
// 运行：node audit.mjs（在任意目录执行均可）。
import { readFileSync } from "node:fs";
function audit(m,c,bib,s,r,c336,c177) {
  const errs=[], sections=[], records=new Map(), evidence=new Set(), sel=new Map(), orderedChapterIds=[];
  let heading="";
  for(const line of c.split("\n")){
    if(line.startsWith("## "))heading=line;
    const a=line.match(/^\| (C\d{3}) \|/);
    if(a){const id=a[1];if(!records.has(id)){records.set(id,line);if(/\| K(?:[：；（ ]|\|)/.test(line))evidence.add(id)}else if(line.includes("https://"))evidence.add(id)}
    else {const x=line.match(/^- (C\d{3})：/);if(x&&line.includes("https://")&&/第九轮|第十一轮/.test(heading))evidence.add(x[1])}
  }
  for(const id of evidence)if(!records.has(id))errs.push("未登记证据编号 "+id);
  const ids=[...records.keys()].sort();
  ids.forEach((id,i)=>{if(id!=="C"+String(i+1).padStart(3,"0"))errs.push("候选编号不连续 "+id)});
  const chapters=m.split(/^\\chapter\{/m).slice(1);let exercises=0,solutions=0;const chapterIds=new Set();
  if(chapters.length!==100)errs.push("试写主稿章数非100： "+chapters.length);
  for(const [i,ch] of chapters.entries()){
    const chapterLabels=[...ch.matchAll(/\\label\{(?:chap|ch):([^}]+)\}/g)].map(x=>x[1]);
    if(chapterLabels.length!==1||!/^c\d{3}$/.test(chapterLabels[0]||""))errs.push("第"+(i+1)+"章缺少唯一规范候选标签");
    else {const id=chapterLabels[0].toUpperCase();if(!records.has(id))errs.push("未登记章节候选 "+id);if(chapterIds.has(id))errs.push("候选重复试写 "+id);chapterIds.add(id);orderedChapterIds.push(id);}
    if(/\\label\{ch:/.test(ch))errs.push("第"+(i+1)+"章使用旧标签前缀");
    const n=(ch.match(/^\\section\{/gm)||[]).length;
    const qs=[...ch.matchAll(/^\\paragraph\{习题(\d+)。/gm)].map(a=>Number(a[1]));
    const a=(ch.match(/^\\paragraph\{解答。/gm)||[]).length;
    sections.push({chapter:i+1,sections:n,exercises:qs.length,solutions:a});
    exercises+=qs.length;solutions+=a;
    const qa=[...ch.matchAll(/^\\paragraph\{(习题\d+。|解答。)/gm)].map(x=>x[1]);
    if(qa.some((v,k)=>v!==(k%2?"解答。":"习题"+(Math.floor(k/2)+1)+"。")))errs.push("第"+(i+1)+"章习题解答未交替配对");
    if(n!==14)errs.push("第"+(i+1)+"章节数非14");
    if(qs.length<10||qs.length>15||qs.length!==a||qs.some((v,k)=>v!==k+1))errs.push("第"+(i+1)+"章习题数、顺序或解答数异常");
  }
  // 章节登记表必须与主稿章节顺序逐项一致，避免目录和正文错位。
  const registerRows=[...r.matchAll(/^\|\s*(\d+)\s*\|\s*(C\d{3})\s*\|/gm)]
    .map(x=>({number:Number(x[1]),id:x[2]}));
  if(registerRows.length!==100)errs.push("章节登记表行数非100："+registerRows.length);
  if(new Set(registerRows.map(x=>x.id)).size!==registerRows.length)errs.push("章节登记表候选编号重复");
  for(const [i,row] of registerRows.entries()){
    if(row.number!==i+1)errs.push("章节登记表序号异常："+row.number);
    if(row.id!==orderedChapterIds[i])errs.push("章节登记表与主稿顺序不一致："+row.id);
    if(!records.has(row.id))errs.push("章节登记表候选未登记："+row.id);
  }
  // 独立比较稿：与主稿分开统计，严格检查题解交替及引用。
  function trial(content,id) {
    const chapters=(content.match(/^\\chapter\{/gm)||[]).length;
    const labels=[...content.matchAll(/\\label\{chap:(c\d{3})\}/g)].map(x=>x[1].toUpperCase());
    const sections=(content.match(/^\\section\{/gm)||[]).length;
    const qa=[...content.matchAll(/^\\paragraph\{(习题\d+。|解答。)/gm)].map(x=>x[1]);
    const exercises=qa.filter(x=>x!=="解答。").length,solutions=qa.length-exercises;
    if(chapters!==1||labels.length!==1||labels[0]!==id||!records.has(id)||chapterIds.has(id))errs.push(id+"替换试稿身份异常");
    if(sections!==14)errs.push(id+"替换试稿节数非14");
    if(exercises!==15||solutions!==15||qa.some((v,i)=>v!==(i%2?"解答。":"习题"+(Math.floor(i/2)+1)+"。")))errs.push(id+"替换试稿题解数量或配对异常");
    const localLabels=[...content.matchAll(/\\label\{([^}]+)\}/g)].map(x=>x[1]);
    const localSet=new Set(localLabels),mainSet=new Set([...m.matchAll(/\\label\{([^}]+)\}/g)].map(x=>x[1]));
    if(localSet.size!==localLabels.length||localLabels.some(x=>mainSet.has(x)))errs.push(id+"替换试稿标签重复");
    const bibSet=new Set([...bib.matchAll(/@\w+\{([^,]+),/g)].map(x=>x[1]));
    for(const x of content.matchAll(/\\(?:no)?cite(?:\[[^\]]*\])*\{([^}]+)\}/g))for(const k of x[1].split(",").map(t=>t.trim()))if(!bibSet.has(k))errs.push(id+"缺失Bib键 "+k);
    for(const x of content.matchAll(/\\(?:eq|page|auto)?ref\{([^}]+)\}/g))if(!localSet.has(x[1]))errs.push(id+"独立试稿缺失交叉引用 "+x[1]);
    const stack=[];for(const x of content.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])errs.push(id+"环境失配 "+x[2])}if(stack.length)errs.push(id+"未闭合环境");
    return {chapters,labels,sections,exercises,solutions};
  }
  const c336Trial=trial(c336,"C336"),c177Trial=trial(c177,"C177");
  // 出版结构门槛：仅检出结构异常，不代替逐页数学及排版复核。
  const beginDoc=(m.match(/\\begin\{document\}/g)||[]).length;
  const endDoc=(m.match(/\\end\{document\}/g)||[]).length;
  if(beginDoc!==1||endDoc!==1||!m.trimEnd().endsWith("\\end{document}"))errs.push("主文档边界异常");
  if((m.match(/^\\tableofcontents\b/gm)||[]).length!==1)errs.push("目录命令缺失或重复");
  if((m.match(/\\printbibliography\b/g)||[]).length!==1)errs.push("全书文献表命令缺失或重复");
  if((m.match(/\\begin\{titlepage\}/g)||[]).length!==1)errs.push("封面环境缺失或重复");
  if(!/\\addbibresource\{references\.bib\}/.test(m))errs.push("未登记主文献库");
  const labels=[...m.matchAll(/\\label\{([^}]+)\}/g)].map(a=>a[1]), keys=[...bib.matchAll(/@\w+\{([^,]+),/g)].map(a=>a[1]);
  const ls=new Set(labels),ks=new Set(keys);
  if(ls.size!==labels.length)errs.push("重复LaTeX标签");if(ks.size!==keys.length)errs.push("重复Bib键");
  for(const x of m.matchAll(/\\(?:no)?cite(?:\[[^\]]*\])*\{([^}]+)\}/g))for(const k of x[1].split(",").map(t=>t.trim()))if(!ks.has(k))errs.push("缺失Bib键 "+k);
  for(const x of m.matchAll(/\\(?:eq|page|auto)?ref\{([^}]+)\}/g))if(!ls.has(x[1]))errs.push("缺失交叉引用 "+x[1]);
  // 标签应出现在编号环境，不允许误置于 \[...\]。
  for(const x of m.matchAll(/\\\[((?:(?!\\\]).)*?)\\\]/gs))
    for(const y of x[1].matchAll(/\\label\{([^}]+)\}/g))errs.push("未编号显示公式标签 "+y[1]);
  const stack=[];for(const x of m.matchAll(/\\(begin|end)\{([^}]+)\}/g)){if(x[1]==="begin")stack.push(x[2]);else if(stack.pop()!==x[2])errs.push("环境失配 "+x[2])}if(stack.length)errs.push("未闭合环境 "+stack.join(","));
  for(const l of s.split("\n"))if(/^\| C\d{3} \|/.test(l)){
    const a=l.split("|").slice(1,-1).map(v=>v.trim()),id=a[0],scores=a.slice(1,8);
    if(sel.has(id))errs.push("遴选编号重复 "+id);
    if(!records.has(id))errs.push("遴选编号未登记 "+id);
    if(scores.length!==7||scores.some(v=>!/^([0-5]|待核)$/.test(v)))errs.push("遴选分值格式异常 "+id);
    const nums=scores.filter(v=>/^[0-5]$/.test(v)).length;
    let total=null;
    if(nums===7){total=scores.reduce((t,v,i)=>t+Number(v)*[20,20,20,15,10,10,5][i]/5,0);const mt=(a[8]||"").match(/(\d+)分/);if(mt&&Number(mt[1])!==total)errs.push("遴选加权总分不一致 "+id)}
    sel.set(id,{graded:nums,total});
  }
  return {errors:[...new Set(errs)],candidateIds:records.size,evidenceIds:evidence.size,chapterCount:chapters.length,uniqueChapterIds:chapterIds.size,registerRows:registerRows.length,registerMatchesMain:registerRows.length===orderedChapterIds.length&&registerRows.every((row,i)=>row.number===i+1&&row.id===orderedChapterIds[i]),c336Trial,c177Trial,sections,exercises,solutions,bibKeys:ks.size,selectionIds:sel.size,complete:[...sel].filter(x=>x[1].graded===7).map(([id,v])=>({id,total:v.total})),partial:[...sel.values()].filter(v=>v.graded>0&&v.graded<7).length,unscored:[...sel.values()].filter(v=>v.graded===0).length};
}
const read = name => readFileSync(new URL(name, import.meta.url), "utf8");
const result = audit(read("main.tex"),read("CANDIDATES.md"),read("references.bib"),read("SELECTION.md"),read("CHAPTER-REGISTER.md"),read("C336-replacement.tex"),read("C177-replacement.tex"));
console.log(JSON.stringify(result,null,2));
if(result.errors.length)process.exitCode=1;
