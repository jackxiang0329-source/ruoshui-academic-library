'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['intouchextoucharea','inradiusperimeter','circumradiusperimeter','blundon'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sum=a=>a.reduce((s,x)=>s+x,0),prod=a=>a.reduce((s,x)=>s*x,1),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},area=([a,b,c])=>Math.abs(cross(sub(b,a),sub(c,a)))/2,foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/d(a,b)**2)),cent=p=>mul(p.reduce(add),1/3),polar=(t,r)=>[r*Math.cos(t*Math.PI/180),r*Math.sin(t*Math.PI/180)],pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
function tri(p){const [A,B,C]=p,a=[d(B,C),d(C,A),d(A,B)],s=sum(a)/2,D=area(p),r=D/s,R=prod(a)/(4*D),x=a.map(v=>s-v);return {a,s,D,r,R,x};}
function fromDiff(x){const s=sum(x),a=x.map(v=>s-v),D=Math.sqrt(s*prod(x)),r=D/s,R=prod(a)/(4*D);return {a,s,D,r,R,x};}
const samples=[.125,.5,1,2,8];
function contact(p){const t=tri(p),I=mul(p.map((q,i)=>mul(q,t.a[i])).reduce(add),1/(2*t.s)),q=p.map((_,i)=>foot(I,p[(i+1)%3],p[(i+2)%3])),v=q.map((a,i)=>sub(add(p[(i+1)%3],p[(i+2)%3]),a));for(let i=0;i<3;i++){const a=p[(i+1)%3],b=p[(i+2)%3];ck(d(q[i],I),t.r);ck(d(q[i],a),t.x[(i+1)%3]);ck(d(v[i],a),t.x[(i+2)%3]);pt(add(q[i],v[i]),add(a,b));}ck(area(q),area(v));ck(area(q)/t.D,t.r/(2*t.R));ok(area(q)/t.D<=.25+1e-9);pt(add(cent(q),cent(v)),mul(cent(p),2));ck(Number(d(cent(q),cent(v))<1e-8),Number(Math.max(...t.a)-Math.min(...t.a)<1e-8));}
name='intouchextoucharea';{
 const {A,B,C}=pts();contact([A,B,C]);on('(B)!(I)!(C)','(B)+(C)-(D)','(C)+(A)-(E)','(A)+(B)-(F)',"[DEF]=[D'E'F']");
 for(const x of samples)for(const y of samples)for(const z of samples){const t=fromDiff([x,y,z]),[a,b,c]=t.a,X=(b*b+a*a-c*c)/(2*a);contact([[X,2*t.D/a],[0,0],[a,0]]);}
}
name='inradiusperimeter';{
 const {A,B,T}=pts(),C=[0,1.8*Math.sqrt(3)],I=[0,.6*Math.sqrt(3)],t=tri([A,B,C]);ck(t.r,t.s/(3*Math.sqrt(3)));ck(d(I,T),t.r);ck(dot(sub(I,T),sub(B,T)));ck(d(A,T),t.s/3);ck(d(T,B),t.s/3);on('right angle=I--T--B','r_{\\max}');
 for(const x of samples)for(const y of samples)for(const z of samples){const {s,r}=fromDiff([x,y,z]),q=(x-y)**2+(y-z)**2+(z-x)**2,W=x*(y-z)**2+y*(z-x)**2+z*(x-y)**2;ck(s**3-27*s*r*r,s*q/2+3*W);ok(s*s-27*r*r>=q/2-1e-9);ck(Number(W===0),Number(x===y&&y===z));}
 let prev=0;for(let j=1;j<=60;j++){const t=j/60,r=fromDiff([t,t,3-2*t]).r;ok(r>prev);ck(r*r,t*t*(3-2*t)/3);prev=r;}ck(prev,1/Math.sqrt(3));
}
name='circumradiusperimeter';{
 const p=[90,210,330].map(a=>polar(a,1.95)),q=[...src[name].matchAll(/\\coordinate \((P|Q|T)\) at \(([-\d.]+):([-\d.]+)\);/g)].map(m=>polar(+m[2],+m[3]));ck(q.length,3);for(const v of [...p,...q])ck(d(v,[0,0]),1.95);const a=tri(p),b=tri(q);ck(a.s,3*Math.sqrt(3)*1.95/2);ck(a.D,3*Math.sqrt(3)*1.95**2/4);ok(b.s<a.s);ok(b.D<a.D);on('90+120*\\i','虚线三角形周长严格小于实线');
 for(let i=1;i<36;i++)for(let j=1;j<36-i;j++){const a=i*Math.PI/36,b=j*Math.PI/36,c=Math.PI-a-b,S=Math.sin(a)+Math.sin(b)+Math.sin(c),D=2*Math.sin(a)*Math.sin(b)*Math.sin(c);ok(S<=3*Math.sqrt(3)/2+1e-10);ok(D<=3*Math.sqrt(3)/4+1e-10);ck(Number(Math.abs(S-3*Math.sqrt(3)/2)<1e-10),Number(i===12&&j===12));}
}
function bisect(f,a,b){const sa=Math.sign(f(a));if(sa===Math.sign(f(b)))throw Error('unbracketed root');for(let i=0;i<70;i++){const c=(a+b)/2;if(Math.sign(f(c))===sa)a=c;else b=c;}return (a+b)/2;}
name='blundon';{
 const R=1.8,r=.576,k=.6,vals=[];for(const u of [.2,.8]){const X=2*R*u*Math.sqrt(1-u*u),Y=R*(2*u*u-1),p=[[0,R],[-X,Y],[X,Y]],t=tri(p),I=[0,Y+r];ck(t.R,R);ck(t.r,r);for(let j=0;j<3;j++)ck(d(I,foot(I,p[j],p[(j+1)%3])),r);ck(t.s,2*R*(1+u)*Math.sqrt(1-u*u));ck(t.s*t.s,2*R*R+10*R*r-r*r+(u<.5?1:-1)*2*R*R*k**3);vals.push(t.s*t.s);}ck(vals[0]-vals[1],4*R*R*k**3);on('.2/0,.8/4.5','s=s_{+}','s=s_{-}','4R^2k^3');
 for(const x of samples)for(const y of samples)for(const z of samples){const t=fromDiff([x,y,z]),D=((x-y)*(y-z)*(z-x))**2,B=4*t.r*t.r*(4*t.R*(t.R-2*t.r)**3-(t.s*t.s-2*t.R*t.R-10*t.R*t.r+t.r*t.r)**2);ck(D,B);}
 for(const R of [1,1.8,5])for(const k of [.1,.3,.6,.85])for(const w of [.1,.3,.5,.7,.9]){const r=R*(1-k*k)/2,s=Math.sqrt(2*R*R+10*R*r-r*r+2*R*R*k**3*(2*w-1)),q=4*R*r+r*r,t=s*r*r,f=x=>x**3-s*x*x+q*x-t,h=Math.sqrt(s*s-3*q),a=(s-h)/3,b=(s+h)/3;const x=[bisect(f,0,a),bisect(f,a,b),bisect(f,b,2*s)],T=fromDiff(x);ok(x.every(v=>v>0));ck(T.s,s);ck(T.r,r);ck(T.R,R);}
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
