'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['kosnita','quadorthocenters','delongchamps','eulerOH','incenterH','lemoinemin'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),pts=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]])),on=(...s)=>ok(s.every(x=>src[name].includes(x))),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},col=(a,b,c)=>ck(cross(sub(b,a),sub(c,a))),perp=(a,b,c,e)=>ck(dot(sub(b,a),sub(e,c))),mid=(a,b)=>mul(add(a,b),.5),foot=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a)))),sum=p=>p.reduce(add,[0,0]),sides=([A,B,C])=>[d(B,C),d(C,A),d(A,B)],area=([A,B,C])=>Math.abs(cross(sub(B,A),sub(C,A)))/2,bary=(p,w)=>mul(sum(p.map((v,i)=>mul(v,w[i]))),1/w.reduce((a,b)=>a+b,0));
function circum(a,b,c){const u=sub(b,a),v=sub(c,a),D=cross(u,v),p=dot(u,u)/2,q=dot(v,v)/2;ok(Math.abs(D)>1e-8);return add(a,[(p*v[1]-q*u[1])/D,(u[0]*q-v[0]*p)/D]);}
function ortho(p,O,H){pt(H,sub(sum(p),mul(O,2)));for(let i=0;i<3;i++)perp(p[i],H,p[(i+1)%3],p[(i+2)%3]);}
name='kosnita';{
 const {A,B,C,O,U,V,W,K}=pts(src[name]),p=[A,B,C],q=[U,V,W],r=[2.5,3.535533906,1.58113883];pt(O,circum(...p));for(let i=0;i<3;i++){const a=p[i],b=p[(i+1)%3],c=p[(i+2)%3];pt(q[i],circum(O,b,c));for(const v of [O,b,c])ck(d(q[i],v),r[i]);col(a,q[i],K);ok(dot(sub(K,a),sub(K,q[i]))<=0);}on('densely dotted','(A)--(U) (B)--(V) (C)--(W)');
}
name='quadorthocenters';{
 const panels=src[name].split('\\begin{scope}').slice(1),p=pts(panels[0]),q=pts(panels[1]);for(const k of Object.keys(p))pt(p[k],q[k]);const {P12,P13,P14,P23,P24,P34,M,H1,H2,H3,H4,Q1,Q2,Q3,Q4}=p;
 const lines=[[P12,P13],[P12,P23],[P13,P23],[P14,P24]],tri=[[P12,P13,P23],[P12,P14,P24],[P13,P14,P34],[P23,P24,P34]],hs=[H1,H2,H3,H4],qs=[Q1,Q2,Q3,Q4];
 for(let i=0;i<4;i++){const [a,b]=lines[i],f=foot(M,a,b);pt(qs[i],sub(mul(f,2),M));perp(M,qs[i],a,b);col(a,b,mid(M,qs[i]));const o=circum(...tri[i]);ck(d(M,o),d(tri[i][0],o));ortho(tri[i],o,hs[i]);col(Q1,Q3,hs[i]);col(Q1,Q3,qs[i]);}
 pt(H1,H2);ok(d(H3,H4)>1e-6);ok(d(H1,H3)>1e-6&&d(H1,H4)>1e-6);perp(P12,P13,P12,P23);col(P13,P23,P34);col(P14,P24,P34);on('right angle=P13--P12--P23','H_1=H_2');
}
name='delongchamps';{
 const {A,B,C,O,H,L}=pts(src[name]),p=[A,B,C],r=sides(p);pt(O,circum(...p));ortho(p,O,H);pt(L,sub(mul(O,2),H));for(let i=0;i<3;i++)ck(d(L,p[i])**2-r[i]**2,-8);
 for(const [i,j,u,v] of [[0,1,[0,2],[6,0]],[1,2,[3,-3],[3,5]],[2,0,[0,-2],[6,4]]]){col(u,v,L);perp(u,v,p[i],p[j]);for(const t of [u,v])ck(d(t,p[i])**2-r[i]**2-(d(t,p[j])**2-r[j]**2));}
 on('(A) circle (4)','(B) circle ({sqrt(18)})','(C) circle ({sqrt(10)})','(L)--(0,2) (L)--(6,0)','(3,-3)--(3,5)','(L)--(0,-2) (L)--(6,4)','= -8'.replace(' ',''));
}
name='eulerOH';{
 for(const [i,s] of src[name].split('\\begin{scope}').slice(1).entries()){const {A,B,C,O,H}=pts(s),p=[A,B,C],r=d(O,A),l=sides(p);for(const v of p)ck(d(O,v),Math.sqrt(5));ortho(p,O,H);ck(d(O,H)**2,9*r*r-l.reduce((a,b)=>a+b*b,0));ck(d(O,H)**2,i?17:1);const cos=p.map((a,j)=>{const b=p[(j+1)%3],c=p[(j+2)%3];return dot(sub(b,a),sub(c,a))/(d(a,b)*d(a,c));});ck(d(O,H)**2-r*r,-8*r*r*cos.reduce((a,b)=>a*b,1));ok(i?d(O,H)>r:d(O,H)<r);}
 on('OH=1<R=\\sqrt5','OH=\\sqrt{17}>R=\\sqrt5','(O)--(C)');
}
name='incenterH';{
 const {A,B,C,O,H,I}=pts(src[name]),p=[A,B,C],l=sides(p),s=l.reduce((a,b)=>a+b,0)/2,R=d(O,A),r=area(p)/s;pt(O,circum(...p));ortho(p,O,H);pt(I,bary(p,l));for(let j=0;j<3;j++){const a=p[j],b=p[(j+1)%3],f=foot(I,a,b);ck(d(I,f),r);perp(I,f,a,b);}ck(r,1.052177634);ck(d(I,H)**2,4*R*R-2*R*r-l.reduce((a,b)=>a+b**3,0)/(2*s));ck(d(I,H)**2,4*R*R+4*R*r+3*r*r-s*s);ck(d(I,O)**2,R*R-2*R*r);on('right angle=I--J--C','(I)--(J)');
}
name='lemoinemin';{
 const {A,B,C}=pts(src[name]),p=[A,B,C],l=sides(p),delta=area(p),K=[56/44,48/44],T=l.reduce((s,a)=>s+a*a,0),t=2*delta/T;pt(K,bary(p,l.map(a=>a*a)));on('({(16+40)/44},{48/44})','right angle=K--D--C','right angle=K--E--A','right angle=K--F--B','d_a:d_b:d_c=a:b:c');
 const dist=x=>p.map((_,i)=>{const a=p[(i+1)%3],b=p[(i+2)%3];return cross(sub(b,a),sub(x,a))/d(a,b);});const ds=dist(K);for(let i=0;i<3;i++)ck(ds[i],t*l[i]);ck(dot(ds,ds)+ds[2]**2,4*delta*delta/T);
 for(const w of [[1,1,1],[2,3,5],[16,18,10],[.001,1,1]]){const S=l.reduce((s,a,i)=>s+a*a/w[i],0),z=bary(p,l.map((a,i)=>a*a/w[i])),star=l.map((a,i)=>2*delta*a/(S*w[i]));for(let i=0;i<3;i++)ck(dist(z)[i],star[i]);for(const x of [[-3,2],[1,1],[5,4],z]){const v=dist(x);ck(v.reduce((s,a,i)=>s+a*l[i],0),2*delta);ck(v.reduce((s,a,i)=>s+w[i]*a*a,0)-4*delta*delta/S,v.reduce((s,a,i)=>s+w[i]*(a-star[i])**2,0));}}
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
