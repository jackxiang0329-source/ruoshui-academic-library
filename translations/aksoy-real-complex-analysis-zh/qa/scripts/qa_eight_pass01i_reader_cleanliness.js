require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// Aksoy fixed eight-round proofread, pass 1/8, original PDF physical pages 1–51.
// Node entry: node qa_eight_pass01i_reader_cleanliness.js (from source directory).
// These 1008 STATIC source assertions were separately executed with in-memory V8.
// The committed Node script has NOT been independently executed by Node.
// No PDF, font, TikZ rendering, XeLaTeX or full-page acceptance is implied.
const fs=require('node:fs'),path=require('node:path');
const names=[
 'aksoy_main.tex','aksoy_p15_20.tex','aksoy_exercises_p20_23.tex',
 'aksoy_solutions_23_ex1_15_eightpass.tex','aksoy_p23_27.tex',
 'aksoy_p27_31.tex','aksoy_solutions_28_ex1_6_eightpass.tex',
 'aksoy_p32_36.tex','aksoy_p37_41.tex',
 'aksoy_solutions_37_ex1_13_eightpass.tex'
];
const sources=Object.fromEntries(names.map(n=>
 [n,fs.readFileSync(path.join(__dirname, '../..',n),'utf8')]));
const main=sources['aksoy_main.tex'];
const first=main.slice(0,main.indexOf('\\input{aksoy_p42_45.tex}'));
const scoped=names.map(n=>({name:n,text:n==='aksoy_main.tex'?first:sources[n]}));
let count=0;const counts={};
function check(value,group,context){
 if(!value)throw Error('FAIL '+group+': '+context);
 count++;counts[group]=(counts[group]||0)+1;
}
const forbidden=[
 '旧译稿','译稿','本轮','本译稿','XeLaTeX','中文PDF','源码','历史勘误',
 '未编译','见新增完整','列入勘误','已在译稿','具体编译'
];
let translatorNotes=0;
for(const f of scoped){
 const text=f.text;
 for(const m of text.matchAll(/\\transnote\{/g)){
  const start=m.index+11;
  let depth=0,end=start;
  for(;end<text.length;end++){
   if(text[end]==='{')depth++;
   else if(text[end]==='}'){
    if(depth===0)break;
    depth--;
   }
  }
  check(end<text.length,'closed translator note',f.name);
  const note=text.slice(start,end);
  for(const word of forbidden)
   check(!note.includes(word),
    'reader notes free of draft language',f.name+'/'+word);
  translatorNotes++;
 }
 // The main file must be checked whole, because its document environment
 // closes AFTER the first-round chapter boundary.
 const raw=f.name==='aksoy_main.tex'?main:text;
 const env=[];
 for(const m of raw.matchAll(/\\(begin|end)\{([A-Za-z*]+)\}/g)){
  if(m[1]==='begin')env.push(m[2]);
  else check(env.pop()===m[2],'environment pairing',f.name);
 }
 check(env.length===0,'environments closed',f.name);
 let braces=0,display=0,inline=false;
 for(let j=0;j<raw.length;j++){
  const ch=raw[j];
  if(ch==='%'&&(j===0||raw[j-1]!=='\\')){
   j=raw.indexOf('\n',j);
   if(j<0)break;
   continue;
  }
  if(ch==='\\'){
   if(raw[j+1]==='\\'||['{','}','$','%'].includes(raw[j+1])){
    j++;continue;
   }
   if(raw[j+1]==='['){display++;j++;continue;}
   if(raw[j+1]===']'){
    display--;j++;
    check(display>=0,'display math no underflow',f.name);
    continue;
   }
  }
  if(ch==='{')braces++;
  if(ch==='}')braces--;
  if(ch==='$')inline=!inline;
  if(braces<0)throw Error('TeX brace underflow: '+f.name);
 }
 check(braces===0,'braces balanced',f.name);
 check(display===0,'display math closed',f.name);
 check(!inline,'inline math closed',f.name);
}
check(translatorNotes===43,'translator note count',translatorNotes);
const labels=[],refs=[];
for(const f of scoped){
 for(const m of f.text.matchAll(/\\label\{([^}]+)\}/g))labels.push(m[1]);
 for(const m of f.text.matchAll(/\\(?:eqref|ref|autoref|pageref)\{([^}]+)\}/g))
  refs.push(m[1]);
}
check(labels.length===16,'first51 labels',labels.length);
check(refs.length===16,'first51 refs',refs.length);
check(new Set(labels).size===16,'unique labels',labels.length);
for(const name of refs)check(labels.includes(name),'resolved refs',name);
for(let i=1;i<=15;i++)
 check(labels.includes('fig:1-'+i),'figure labels',i);
for(let i=10;i<=15;i++)
 check(refs.includes('fig:1-'+i),'figure refs',i);
const sections=[
 ['aksoy_solutions_23_ex1_15_eightpass.tex',15,'aksoy_exercises_p20_23.tex'],
 ['aksoy_solutions_28_ex1_6_eightpass.tex',6,'aksoy_p27_31.tex'],
 ['aksoy_solutions_37_ex1_13_eightpass.tex',13,'aksoy_p37_41.tex']
];
for(const [name,expected,parent] of sections){
 const items=[...sources[name].matchAll(/\\item\[(\d+)\.\]/g)].map(x=>+x[1]);
 check(items.length===expected,'exercise count',name);
 for(let i=1;i<=expected;i++)
  check(items[i-1]===i,'exercise sequential',name+'/'+i);
 check(sources[parent].includes('\\input{'+name+'}'),
  'solution wired',name);
}
for(const n of names.slice(1).filter(x=>!x.includes('solutions')))
 check(first.includes('\\input{'+n+'}'),'main chapter wiring',n);
for(const [n,phrase] of [
 ['aksoy_p27_31.tex','\\textbf{正确命题及证明'],
 ['aksoy_p37_41.tex','\\textbf{译校解答'],
 ['aksoy_p37_41.tex','\\textbf{【独立修订版及证明】']
])check(!sources[n].includes(phrase),'duplicate exercise proofs removed',n);
for(const [n,fragment] of [
 ['aksoy_solutions_28_ex1_6_eightpass.tex','\\alpha\\ne0'],
 ['aksoy_solutions_37_ex1_13_eightpass.tex','\\sup(AB)&=\\max'],
 ['aksoy_solutions_23_ex1_15_eightpass.tex','D=\\{a\\in A'],
 ['aksoy_p32_36.tex','a-\\sqrt2<r<b-\\sqrt2'],
 ['aksoy_main.tex','\\mathcal R\\in\\mathcal R']
])check(sources[n].includes(fragment),
 'math corrections preserved',n);
if(count!==1008)throw Error('Expected 1008; observed '+count);
console.log('PASS:',count,'static checks, 43 cleaned translator notes',counts);
