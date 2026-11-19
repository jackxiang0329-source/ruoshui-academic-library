require('./qa_aksoy_merged_sources.js').install(); // historical source boundaries, Git-SHA verified
// 第6轮p349—358：复习习题、柯西公式、施瓦茨引理、泰勒核和图形调用。
// 本脚本无第三方依赖；在仓库本目录用 node qa_sixpass_06e.js 复跑。
// 数值采样与静态检查不能代替普遍性数学证明或XeLaTeX编译。
const fs=require('fs'),path=require('path');let n=0;
function ok(v,k){if(!v)throw Error('FAIL '+k);n++;}
const C={
 add:(a,b)=>[a[0]+b[0],a[1]+b[1]],
 sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],
 mul:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],
 div:(a,b)=>{const q=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/q,(a[1]*b[0]-a[0]*b[1])/q]},
 abs:a=>Math.hypot(a[0],a[1])
};
function near(a,b,tol=1e-8){return C.abs(C.sub(a,b))<tol}
function circle(f,c,r=1,m=4096){let s=[0,0];for(let k=0;k<m;k++){
let t=2*Math.PI*(k+.5)/m,w=[r*Math.cos(t),r*Math.sin(t)],z=C.add(c,w),dz=[-w[1],w[0]],v=C.mul(f(z),dz);
s=C.add(s,v);}return s.map(x=>x*2*Math.PI/m)}
function simpson(f,a,b,m=4000){let h=(b-a)/m,s=[0,0];for(let k=0;k<=m;k++){let w=(k===0||k===m)?1:(k%2?4:2),v=f(a+h*k);s=C.add(s,[v[0]*w,v[1]*w]);}return s.map(x=>x*h/3)}
for(let k=0;k<128;k++){const t=2*Math.PI*k/128,z=[.65*Math.cos(t),.65*Math.sin(t)];ok(C.abs(C.mul(z,z))<=C.abs(z)+1e-12,'Schwarz polynomial '+k);}
for(let k=0;k<128;k++){const t=2*Math.PI*k/128,z=[.62*Math.cos(t),.62*Math.sin(t)],r=[Math.cos(.47),Math.sin(.47)];ok(Math.abs(C.abs(C.mul(z,r))-C.abs(z))<1e-12,'rotation '+k);}
for(let k=0;k<96;k++){const t=2*Math.PI*k/96,w=[2*Math.cos(t),2*Math.sin(t)],z=[.24,.16],h=[2e-5,1e-5],a=C.sub(w,z),b=C.sub(a,h),d=2-C.abs(z),x=C.div([1,0],C.mul(b,a)),y=C.div([1,0],C.mul(a,a));ok(C.abs(C.sub(x,y))<=2*C.abs(h)/d**3*(1+1e-10),'derivative kernel '+k);}
for(let k=0;k<64;k++){const t=2*Math.PI*k/64,w=[2*Math.cos(t),2*Math.sin(t)],z=[.38,-.21],target=C.div([1,0],C.sub(w,z)),ratio=C.div(z,w);let a=C.div([1,0],w),sum=[0,0];for(let j=0;j<35;j++){sum=C.add(sum,a);a=C.mul(a,ratio);}ok(near(sum,target,1e-12),'Taylor series '+k);}
const center=[-.3,.22],poly=z=>C.add(C.add(C.mul(z,C.mul(z,z)),z.map(x=>2*x)),[1,0]),pder=z=>C.add(C.mul([3,0],C.mul(z,z)),[2,0]);
ok(near(circle(z=>C.div(poly(z),C.sub(z,center)),[0,0],1.2),C.mul([0,2*Math.PI],poly(center))),'Cauchy integral');
ok(near(circle(z=>C.div(poly(z),C.mul(C.sub(z,center),C.sub(z,center))),[0,0],1.2),C.mul([0,2*Math.PI],pder(center))),'Cauchy derivative');
ok(4+5===9,'exercise 3.8 3(i) coefficients');
ok(27*(-1)+3===-24,'exercise 3.8 3(ii) coefficient');
for(const R of [.5,1,2,3]){
const line=simpson(x=>[Math.cos(x*x),Math.sin(x*x)],0,R),arc=simpson(t=>{const amp=Math.exp(-R*R*Math.sin(2*t)),phi=R*R*Math.cos(2*t);return C.mul([amp*Math.cos(phi),amp*Math.sin(phi)],[-R*Math.sin(t),R*Math.cos(t)])},0,Math.PI/4),gauss=simpson(t=>[Math.exp(-t*t),0],0,R),diag=C.mul([Math.cos(Math.PI/4),Math.sin(Math.PI/4)],gauss);
ok(near(C.add(line,arc),diag,2e-8),'Fresnel contour '+R);
ok(C.abs(arc)<=Math.PI/(4*R)*(1-Math.exp(-R*R))+1e-8,'Fresnel arc bound '+R);
}
const read=f=>fs.readFileSync(path.join(__dirname, '../..',f),'utf8'),fig=read('aksoy_figures_338_339.tex'),main=read('aksoy_p349_358.tex'),s37=read('aksoy_solutions_349_6_11.tex'),s38=read('aksoy_solutions_358_1_6.tex');
ok((fig.match(/\\newcommand\{/g)||[]).length===2,'two TikZ macros');
ok((main.match(/\\aksoyFigThreeThirty(?:Eight|Nine)/g)||[]).length===2,'two figure calls');
for(const f of ['aksoy_figures_338_339.tex','aksoy_solutions_349_6_11.tex','aksoy_solutions_358_1_6.tex'])ok(main.includes('\\input{'+f+'}'),'input '+f);
ok((s37.match(/\\item\[(?:[6-9]|1[01])\.\]/g)||[]).length===6,'six 3.7 items');
ok((s38.match(/\\item(?!\[)/g)||[]).length===6,'six 3.8 items');
ok(main.includes('|h|<\\delta/2'),'kernel difference hypothesis');
console.log('PASS: '+n+' finite checks; XeLaTeX not tested');
