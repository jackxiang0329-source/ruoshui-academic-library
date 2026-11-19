// 第6/6轮：原书印刷383—394页书末参考文献与索引静态回归。
// 在书稿目录执行：node qa_sixpass_06j_endmatter.js；无第三方依赖。
// 本脚本不验证原书全部书目信息的权威性，不生成 PDF、不调用 XeLaTeX。
require('./qa_aksoy_merged_sources.js').install(); // archived original backmatter, Git SHA verified
const fs=require('node:fs'),path=require('node:path');
const read=name=>fs.readFileSync(path.join(__dirname, '../..',name),'utf8');
const bib=read('aksoy_backmatter_author_bibliography.tex');
const index=read('aksoy_index_cn.tex');
const main=read('aksoy_main.tex');
let checked=0;
function assert(cond,why){if(!cond)throw new Error('FAIL: '+why);checked++;}
const refs=[...bib.matchAll(/\\item\[\{\[(\d+)\]\}\]/g)].map(m=>Number(m[1]));
for(let n=1;n<=56;n++)
 assert(refs[n-1]===n,'bibliography numbering ['+n+']');
const rows=index.split('\n').filter(
 line=>line.includes(' & ')&&line.trim().endsWith('\\\\')&&!line.includes('\\textbf')
);
const names=new Set(),allPages=[];
for(let i=0;i<rows.length;i++){
 const c=rows[i].trim().replace(/\\\\\s*$/,'').split(/\s*&\s*/);
 if(c.length!==4)throw new Error('Unexpected index column count in row '+(i+1));
 for(let j of [0,2]){
   const title=c[j],pages=c[j+1].split(',').map(s=>Number(s.trim()));
   assert(Boolean(title)&&!names.has(title)&&pages.length>0
    &&pages.every(n=>Number.isInteger(n)&&n>=1&&n<=382),
    'index term '+title);
   names.add(title);allPages.push(...pages);
 }
}
const structural=[
 ['56 citations',refs.length===56],
 ['144 index rows',rows.length===144],
 ['288 index entries',names.size===288],
 ['author contents line',bib.includes('\\addcontentsline{toc}{chapter}{作者简介}')],
 ['references contents line',bib.includes('\\addcontentsline{toc}{chapter}{参考文献}')],
 ['index contents line',index.includes('\\addcontentsline{toc}{chapter}{原著主题索引}')],
 ['author hyperlink anchor',bib.includes('\\chapter*{作者简介}\n\\markboth{作者简介}{作者简介}\n\\phantomsection')],
 ['references hyperlink anchor',bib.includes('\\chapter*{参考文献}\n\\markboth{参考文献}{参考文献}\n\\phantomsection')],
 ['index hyperlink anchor',index.includes('\\chapter*{原著主题索引}\n\\markboth{原著主题索引}{原著主题索引}\n\\phantomsection')],
 ['bibliography 26 corrected',bib.includes('[26]}] J. E. Marsden and M. J. Hoffman.')],
 ['bibliography 26 old misprint absent',!bib.includes('M. Hoffman and M. J. E. \\emph')],
 ['publisher verified source note',bib.includes('Macmillan Learning')],
 ['original pagination caption',index.includes('本表保留原著英文索引的印刷页码')],
 ['backmatter present',bib.includes('\\backmatter')],
 ['index longtable paired',index.includes('\\begin{longtable}')&&index.includes('\\end{longtable}')],
 ['main references include',main.includes('\\input{aksoy_backmatter_author_bibliography.tex}')],
 ['main index include',main.includes('\\input{aksoy_index_cn.tex}')],
 ['index min 2 max 380',Math.min(...allPages)===2&&Math.max(...allPages)===380],
 ['one reference 26',bib.split('\\item[{[26]}]').length===2]
];
for(const [desc,pred]of structural)assert(pred,desc);
if(checked!==363)throw new Error('Expected 363 assertions, got '+checked);
console.log('PASS: '+checked+' checks = 56 bibliography + 288 index + 19 structure');
console.log('Reference numbers 1–56; index terms 288; original-page pointers '+allPages.length);
