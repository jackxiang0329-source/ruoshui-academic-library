'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['radiusvieta','exreciprocal','exradiisum','exradiiproduct'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]])),sum=a=>a.reduce((s,x)=>s+x,0),prod=a=>a.reduce((s,x)=>s*x,1),pair=([x,y,z])=>x*y+y*z+z*x,disc=([x,y,z])=>((x-y)*(y-z)*(z-x))**2;
function tri(p){const [A,B,C]=p,a=[d(B,C),d(C,A),d(A,B)],s=sum(a)/2,D=Math.abs(cross(sub(B,A),sub(C,A)))/2,r=D/s,R=prod(a)/(4*D),x=a.map(v=>s-v),ex=x.map(v=>D/v);return {a,s,D,r,R,x,ex};}
function fromDiff(x){const s=sum(x),a=x.map(v=>s-v),D=Math.sqrt(s*prod(x)),r=D/s,R=prod(a)/(4*D),ex=x.map(v=>D/v);return {a,s,D,r,R,x,ex};}
function centers(p,a){return [[1,1,1],[-1,1,1],[1,-1,1],[1,1,-1]].map(w=>{const v=w.map((x,i)=>x*a[i]);return mul(p.map((q,i)=>mul(q,v[i])).reduce(add),1/sum(v));});}
function tangencies(p,c,r){for(let i=0;i<3;i++){const a=p[i],b=p[(i+1)%3],v=sub(b,a);ck(Math.abs(cross(v,sub(c,a)))/d(a,b),r);}}
const samples=[.125,.5,1,2,8];
name='radiusvieta';{
 const {A,B,C,I,D,E,F}=pts(),p=[A,B,C],t=tri(p);pt(I,centers(p,t.a)[0]);for(const [q,a,b] of [[D,B,C],[E,A,B],[F,A,C]]){ck(cross(sub(b,a),sub(q,a)));ck(dot(sub(I,q),sub(b,a)));ck(d(I,q),t.r);}for(const [a,b,x] of [[A,E,2],[A,F,2],[B,E,1],[B,D,1],[C,D,3],[C,F,3]])ck(d(a,b),x);ck(pair(t.x),11);ck(4*t.R*t.r+t.r*t.r,11);on('x=2,\\ y=1,\\ z=3','right angle=I--F--C');
 for(const x of samples)for(const y of samples)for(const z of samples){const t=fromDiff([x,y,z]);ck(sum(t.x),t.s);ck(pair(t.x),4*t.R*t.r+t.r*t.r);ck(prod(t.x),t.s*t.r*t.r);ck(prod(t.a),4*t.R*t.D);}
}
name='exreciprocal';{
 const {A,B,C,I,Ia,Ib,Ic}=pts(),p=[A,B,C],t=tri(p),c=[I,Ia,Ib,Ic],r=[t.r,...t.ex];for(const [i,q] of c.entries()){pt(q,centers(p,t.a)[i]);tangencies(p,q,r[i]);ck(r[i],[1,3,6,2][i]);}ck(sum(t.ex.map(v=>1/v)),1/t.r);on('1/0,3/0,6/0,0/2','\\frac13+\\frac16+\\frac12=1');
 for(const a of samples)for(const b of samples)for(const c of samples){const ex=[a,b,c],S=pair(ex),s=Math.sqrt(S),x=ex.map(v=>prod(ex)/(s*v)),t=fromDiff(x);ck(t.s,s);for(let i=0;i<3;i++){ck(t.ex[i],ex[i]);const [u,v]=t.a.filter((_,j)=>j!==i);ck((u*u+v*v-t.a[i]**2)/(2*u*v),(S-ex[i]**2)/(S+ex[i]**2));}ck(t.r,prod(ex)/S);ck(sum(ex.map(v=>1/v)),1/t.r);}
}
name='exradiisum';{
 const {A,B,C}=pts(),t=tri([A,B,C]);const circles=[...src[name].matchAll(/\\draw\[[^\]]+\] \(([-\d.]+),([-\d.]+)\) circle \(([-\d.]+)\);/g)].map(m=>m.slice(1).map(Number));ck(circles.length,4);for(const [i,[x,y,r]] of circles.entries()){pt([x,y],centers([A,B,C],t.a)[i]);tangencies([A,B,C],[x,y],r);ck(r,[t.r,...t.ex][i]);}ck(sum(t.ex),11);ck(4*(t.R-2*t.r),2);on('4(R-2r)=11-9=2');
 for(const x of samples)for(const y of samples)for(const z of samples){const t=fromDiff([x,y,z]),gap=4*(t.R-2*t.r),err=([a,b,c])=>(a-b)**2/(a*b)+(b-c)**2/(b*c)+(c-a)**2/(c*a);ck(sum(t.ex),4*t.R+t.r);ck(gap,t.r*err(t.ex));ck(gap,t.r*err(t.x));ok(gap>=-1e-10);ck(Number(Math.abs(gap)<1e-10),Number(x===y&&y===z));}
}
name='exradiiproduct';{
 const {A,B,C,I,U,V,W}=pts(),p=[A,B,C],t=tri(p),c=[I,U,V,W],r=[t.r,...t.ex],actual=[...src[name].matchAll(/\\draw\[[^\]]+\] \((I|U|V|W)\) circle \(([-\d.]+)\);/g)].map(m=>+m[2]);ck(actual.length,4);for(const [i,q] of c.entries()){pt(q,centers(p,t.a)[i]);ck(actual[i],r[i]);tangencies(p,q,actual[i]);}ck(pair(t.ex),t.s*t.s);ck(t.r*prod(t.ex),36);on('r_ar_b+r_br_c+r_cr_a=s^2','rr_ar_br_c=36');
 for(const x of samples)for(const y of samples)for(const z of samples){const t=fromDiff([x,y,z]);ck(pair(t.ex),t.s*t.s);ck(t.r*prod(t.ex),t.D*t.D);for(const v of t.ex)ck((v**3-(4*t.R+t.r)*v*v+t.s*t.s*v-t.D*t.D/t.r)/Math.max(1,v**3),0);ck(disc(t.ex),t.s*t.s/(t.r*t.r)*disc(t.x));ck(Number(disc(t.ex)===0),Number(x===y||y===z||z===x));}
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
