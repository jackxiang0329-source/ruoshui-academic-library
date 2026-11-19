require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6/6轮续审：原书344--348页。运行：node qa_sixpass_06d.js
// 无第三方依赖；数值采样只作回归检验，不能替代严格证明。
const fs = require('node:fs');
const path = require('node:path');
let checks = 0;
function test(value, label) {
  if (!value) throw new Error('FAIL: ' + label);
  checks += 1;
}
for (let k = 0; k <= 256; k++) {
  const t = Math.PI * k / (4 * 256);
  test(Math.sin(2*t) >= 4*t/Math.PI - 1e-14, 'sin chord ' + k);
}
for (let k = 1; k < 256; k++) {
  const t = Math.PI * k / (4 * 256);
  test(-4*Math.sin(2*t) < 0, 'strict concavity ' + k);
}
function mul([a,b],[c,d]) {return [a*c-b*d,a*d+b*c];}
function div([a,b],[c,d]) {
  const den=c*c+d*d;
  return [(a*c+b*d)/den,(b*c-a*d)/den];
}
function contour(f,cx,cy,r=1,n=4096) {
  let x=0,y=0;
  for(let k=0;k<n;k++){
    const t=2*Math.PI*(k+.5)/n;
    const z=[cx+r*Math.cos(t),cy+r*Math.sin(t)];
    const dz=[-r*Math.sin(t),r*Math.cos(t)];
    const q=mul(f(z),dz);
    x+=q[0]*2*Math.PI/n;
    y+=q[1]*2*Math.PI/n;
  }
  return [x,y];
}
function near(actual,expected,label){
  test(Math.hypot(actual[0]-expected[0],actual[1]-expected[1])<1e-8,label);
}
near(contour(z=>div([1,0],mul(z,z)),0,0),[0,0],'exercise 1b');
near(contour(z=>div([1,0],z),3,0),[0,0],'exercise 1c');
near(contour(z=>[z[0],0],0,0),[0,Math.PI],'exercise 3: Re f');
near(contour(z=>[z[1],0],0,0),[-Math.PI,0],'exercise 3: Im f');
near(contour(z=>z,0,0),[0,0],'exercise 3: f itself');
const q=z=>div([1,0],mul(z,z).map((v,i)=>v+z[i]+(i===0?1:0)));
const a=[-.5,Math.sqrt(3)/2],b=[-.5,-Math.sqrt(3)/2];
near(contour(q,a[0],a[1],.2),[2*Math.PI/Math.sqrt(3),0],'exercise 2: first zero');
near(contour(q,b[0],b[1],.2),[-2*Math.PI/Math.sqrt(3),0],'exercise 2: second zero');
near(contour(q,0,0,2),[0,0],'exercise 2: both zeros');
near(contour(q,0,0,.35),[0,0],'exercise 2: neither zero');
for(const n of [0,1,2,3]){
  near(contour(z=>{let r=[1,0];for(let j=0;j<n;j++)r=mul(r,z);return r;},0,0),[0,0],'exercise 4 n='+n);
}
const fig=fs.readFileSync(path.join(__dirname, '../..','aksoy_figures_335_337.tex'),'utf8');
const main=fs.readFileSync(path.join(__dirname, '../..','aksoy_p344_348.tex'),'utf8');
const sols=fs.readFileSync(path.join(__dirname, '../..','aksoy_solutions_348_1_5.tex'),'utf8');
test((fig.match(/\\newcommand\{\\aksoyFigThreeThirty/g)||[]).length===3,'three macros');
test((main.match(/\\aksoyFigThreeThirty(?:Five|Six|Seven)/g)||[]).length===3,'three chapter calls');
test(main.includes('\\input{aksoy_figures_335_337.tex}'),'figure dependency');
test(main.includes('\\input{aksoy_solutions_348_1_5.tex}'),'solution dependency');
test(!main.includes('\\int_0^{\\pi/2}\\ne^'),'bad TeX ne command absent');
test(main.includes("h''(\\theta)=-4\\sin(2\\theta)<0"),'correct second derivative');
test(!sols.includes('\\mathrm{逆时针}'),'TeX-safe orientation');
console.log('PASS: ' + checks + ' focused numerical/source checks');
