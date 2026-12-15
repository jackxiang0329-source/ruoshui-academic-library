'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['perimetermonotonic','brunnminkowski','steinerconvex','isoperimetricconvex'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sub=(a,b)=>a.map((v,i)=>v-b[i]),add=(a,b)=>a.map((v,i)=>v+b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]])),per=p=>p.reduce((s,a,i)=>s+d(a,p[(i+1)%p.length]),0),area=p=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2,width=(p,u)=>Math.max(...p.map(x=>dot(x,u)))-Math.min(...p.map(x=>dot(x,u))),unit=a=>[Math.cos(a),Math.sin(a)];
name='perimetermonotonic';{
 const {p,x,Q}=pts(),K=[[0,0],Q,[2,1.2],[0,1.2]],L=[[0,0],Q,x,[2,1.2],[0,1.2]],delta=d(x,p),D=Math.max(...L.flatMap(a=>L.map(b=>d(a,b)))),n=mul(sub(x,p),1/delta),M=Math.sqrt(D*D-delta*delta),alpha=Math.asin(delta/D),gap=per(L)-per(K);ck(delta,1.3);ck(dot(sub(Q,p),sub(x,p)));for(const y of K)ok(dot(n,sub(x,y))>=delta-1e-9);ck(width(L,n)-width(K,n),delta);ck(gap,2*Math.sqrt(2.05)-1.2);ck(D*D,11.25);ok(gap>=2*(D-M));ok(2*(D-M)>=delta*delta/D);for(let i=0;i<=90;i++){const t=-alpha+2*alpha*i/90,u=unit(t),w=width(L,u)-width(K,u);ok(w>=delta*Math.cos(t)-M*Math.abs(Math.sin(t))-1e-9);}on('right angle=Q--p--x','2\\sqrt{2.05}-1.2','w_L-w_K=\\delta=1.3');
}
name='brunnminkowski';{
 const r=[...src[name].matchAll(/\\fill\[(?:teal|accent)!12\] \(0,0\) rectangle \(([-\d.]+),([-\d.]+)\);/g)].map(m=>m.slice(1).map(Number));ck(r.length,3);ck(r[0][0]*r[0][1],1);ck(r[1][0]*r[1][1],1);pt(r[2],mul(add(r[0],r[1]),.5));ck(r[2][0]*r[2][1],9/8);ck(1*r[0][1],.5);ck(.5*r[1][1],.5);ck(.75*r[2][1]/(9/8),.5);ck(2*(.5-1)**2,.5);for(const a of [.25,.5,1,2,4])for(const b of [.25,.5,1,2,4])for(const l of [0,.25,.5,.75,1]){const w=(1-l)*a+l*b,h=(1-l)/a+l/b,excess=l*(1-l)*(a-b)**2/(a*b);ck(w*h,1+excess);ck(excess,l*(1-l)*a*(1/a-1/b)**2*b);ok(w*h>=1-1e-9);}on('\\frac98-1=\\frac18>0','F(x)=G(T(x))=1/2');
}
name='steinerconvex';{
 const {A,B,C}=pts(),p=[A,B,C],t=.5,edges=p.map((v,i)=>sub(p[(i+1)%3],v)),lengths=edges.map(v=>Math.hypot(...v)),normals=edges.map((v,i)=>[v[1]/lengths[i],-v[0]/lengths[i]]),expected=[[[0,-.5],[4,-.5]],[[4.3,.4],[.3,3.4]],[[-.5,3],[-.5,0]]];ck(area(p),6);ck(per(p),12);for(let i=0;i<3;i++){const a=p[i],b=p[(i+1)%3],u=mul(normals[i],t),q=add(a,u),r=add(b,u);pt(q,expected[i][0]);pt(r,expected[i][1]);ck(dot(edges[i],u));ck(d(a,q),t);ck(area([a,b,r,q]),[2,2.5,1.5][i]);}const theta=53.130102354*Math.PI/180;pt(unit(theta),normals[1]);ck((Math.PI/2)+(theta+Math.PI/2)+(Math.PI-theta),2*Math.PI);ck(area(p)+per(p)*t+Math.PI*t*t,12+Math.PI/4);for(const r of [0,.1,.5,1,2,5]){ck(3.4*2+2*(3.4+2)*r+Math.PI*r*r,3.4*2+(3.4*r+2*r)*2+4*Math.PI*r*r/4);ck(area(p)+per(p)*r+Math.PI*r*r,6+4*r+5*r+3*r+Math.PI*r*r);}on('(4,-.5) arc(-90:53.130102354:.5)','(.3,3.4) arc(53.130102354:180:.5)','|K+tB|=12+\\pi/4');
}
name='isoperimetricconvex';{
 const delta=64-16*Math.PI;ok(delta>0);let prev=Infinity;for(const t of [0,.1,.25,.5,.65,1,2,5,10,100]){const A=4+8*t+Math.PI*t*t,L=8+2*Math.PI*t;ck(L*L-4*Math.PI*A,delta);ck(1-4*Math.PI*A/(L*L),delta/(L*L));ok(delta/(L*L)<prev);prev=delta/(L*L);ck(A-(2+t*Math.sqrt(Math.PI))**2,t*(8-4*Math.sqrt(Math.PI)));}on('A_t=4+8t+\\pi t^2','L_t=8+2\\pi t','64-16\\pi}{(8+2\\pi t)^2}');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
