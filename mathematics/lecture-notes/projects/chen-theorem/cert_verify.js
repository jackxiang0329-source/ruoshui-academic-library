'use strict';
// 端到端证书联检：直接运行仓库证书并与正文整数端点逐项核对。
function verify(tex, half, buch, strong, merge) {
  const assert = (ok, msg) => { if (!ok) throw Error(msg); };
  const ids = [0,1,2,3,4,5,7,8,9,10,13,14];
  const signs = [4,-1,-1,-1,1,1,-2,-2,-1,-1,-1,-1];
  const dirs = signs.map(x => x > 0 ? '下' : '上');
  const J = 10n**15n;
  function block(label) {
    const start = tex.indexOf('\\label{' + label + '}');
    assert(start >= 0 && tex.indexOf('\\label{' + label + '}', start+1) < 0, '正文标签缺失或重复：'+label);
    const end = tex.indexOf('\\end{proof}', start);
    assert(end > start, '正文证明未闭合：'+label);
    return tex.slice(start,end);
  }
  function table(label,values) {
    const part = block(label);
    const rows = [...part.matchAll(/^\s*(\d+)\s*&\s*(\d+)\s*&\s*\\text\{([上下])\}/gm)];
    assert(rows.length===ids.length && values.length===ids.length,'端点数量：'+label);
    for(let i=0;i<ids.length;i++) {
      assert(Number(rows[i][1])===ids[i] && rows[i][2]===values[i] && rows[i][3]===dirs[i], '正文端点/方向不一致：'+label+' M_'+ids[i]);
      assert(/^\d+$/.test(values[i]),'整数端点格式');
    }
    return values.map(BigInt);
  }
  assert(half.scale==='100000000000000' && strong.scale===String(J),'定点尺度');
  assert(JSON.stringify(half.indices)===JSON.stringify(ids) && JSON.stringify(half.directions)===JSON.stringify(dirs),'半水平索引或舍入方向');
  const h=table('lem:1978cert',half.bounds), s=table('prop:fouvrycert',strong.values);
  const sum=a=>a.reduce((v,x,i)=>v+BigInt(signs[i])*x,0n);
  const hn=sum(h), sn=sum(s), delta=[8,10,11].reduce((v,i)=>v+10n*h[i]-s[i],0n);
  assert(hn===BigInt(half.numerator) && BigInt(half.denominator)===4n*J/10n,'原半水平合成');
  assert(sn===BigInt(strong.numerator) && BigInt(strong.den)===4n*J,'强水平合成');
  assert(buch.scale==='100000000000000' && BigInt(buch.max)<=BigInt(buch.threshold) && buch.threshold==='56152200000000','Buchstab阈值');
  assert(block('lem:buchstabgrid').includes(buch.max) && block('lem:buchstabgrid').includes(String(buch.at)), 'Buchstab正文端点');
  const a=sn-delta,b=4n*sn-delta;
  assert(a===BigInt(merge.half.numerator) && BigInt(merge.half.denominator)===4n*J,'半水平合并与实际积分不符');
  assert(b===BigInt(merge.mixed.numerator) && BigInt(merge.mixed.denominator)===16n*J,'混合水平合并与实际积分不符');
  assert(block('prop:half832').includes(String(delta)) && block('prop:half832').includes(String(sn)), '半水平正文组合');
  assert(block('prop:fouvrymix835').includes(String(b)), '混合正文组合');
  assert(block('prop:fouvrycert').includes(String(sn)), '强水平正文组合');
  assert(1000n*a>832n*4n*J && 1000n*b>835n*16n*J && 1000n*sn>836n*4n*J, '最终严格比较');
  return {status:'通过',scope:'仅数值、正文端点与舍入方向；不验证解析接口',tableRows:24,buchstabMax:buch.max,half:{numerator:String(a),denominator:String(4n*J)},mixed:{numerator:String(b),denominator:String(16n*J)},strong:{numerator:String(sn),denominator:String(4n*J)}};
}
function rejectionTests(tex,half,buch,strong,merge) {
  const args=[half,buch,strong,merge];
  let count=0;
  function rejects(name,body) {
    try { body(); } catch(error) { count++; return; }
    throw Error('负向测试未拒绝：'+name);
  }
  function mutate(i,fn) {
    const copy=JSON.parse(JSON.stringify(args));
    fn(copy[i]);
    return copy;
  }
  const row='0&'+half.bounds[0]+'&\\text{下}';
  const changedValue=tex.replace(row,'0&'+String(BigInt(half.bounds[0])+1n)+'&\\text{下}');
  const changedDirection=tex.replace(row,'0&'+half.bounds[0]+'&\\text{上}');
  if(changedValue===tex||changedDirection===tex)throw Error('负向测试正文标记缺失');
  rejects('正文整数',()=>verify(changedValue,...args));
  rejects('舍入方向',()=>verify(changedDirection,...args));
  rejects('实际积分输出',()=>verify(tex,...mutate(2,x=>{x.values[8]=String(BigInt(x.values[8])+1n)})));
  rejects('常数合并输出',()=>verify(tex,...mutate(3,x=>{x.half.numerator='1'})));
  rejects('Buchstab阈值',()=>verify(tex,...mutate(1,x=>{x.threshold='1'})));
  return count;
}
module.exports={verify,rejectionTests};
if(require.main===module) {
  const {spawnSync}=require('node:child_process');
  const {readFileSync}=require('node:fs');
  const {join}=require('node:path');
  function run(name) {
    const p=spawnSync(process.execPath,[join(__dirname,name)],{encoding:'utf8',maxBuffer:1024*1024});
    if(p.error)throw p.error;
    if(p.status!==0)throw Error(name+' 失败：'+(p.stderr||p.signal||p.status));
    return JSON.parse(p.stdout);
  }
  const tex=readFileSync(join(__dirname,'main.tex'),'utf8');
  const actual=['cert_double_sieve.js','cert_buchstab.js','cert_fouvry.js','cert_merge.js'].map(run);
  const result=verify(tex,...actual);
  result.negativeTests=rejectionTests(tex,...actual);
  console.log(JSON.stringify(result,null,2));
}
