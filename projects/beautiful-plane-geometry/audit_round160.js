'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['brianchonconverse','steinerpencils','poleinfinity','desarguesconverse'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),num=s=>{const v=s.replace(/[{}]/g,'').split('/').map(Number);return v.length===1?v[0]:v[0]/v[1];},pts=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \((\{[-\d./]+\}|[-\d.]+),(\{[-\d./]+\}|[-\d.]+)\);/g)].map(m=>[m[1],[num(m[2]),num(m[3])]])),on=(...s)=>ok(s.every(x=>src[name].includes(x))),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],h=p=>[...p,1],line=(a,b)=>cross(h(a),h(b)),col=(a,b,c)=>ck(dot(line(a,b),h(c))),pt=(a,b)=>{for(let i=0;i<a.length;i++)ck(a[i],b[i]);},mul=(M,v)=>M.map(r=>dot(r,v)),det=M=>dot(M[0],cross(M[1],M[2])),aff=p=>p.slice(0,2).map(v=>v/p[2]),mid=(a,b)=>a.map((v,i)=>(v+b[i])/2);
function triples(n){const r=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)r.push([i,j,k]);return r;}
name='brianchonconverse';{
 const p=pts(src[name]),v=Array.from({length:6},(_,i)=>p['V'+(i+1)]),L=v.map((u,i)=>line(u,v[(i+1)%6]));
 const t=src[name].match(/\\foreach \\x\/\\y in \{([^}]+)\}/)[1].split(',').map(s=>s.split('/').map(Number));ck(t.length,6);
 for(let i=0;i<6;i++){const [a,b,c]=L[i],q=t[i];ck(4*a*a+b*b,c*c);pt(q,[-4*a/c,-b/c]);ck(q[0]**2/4+q[1]**2,1);col(v[i],v[(i+1)%6],q);ok(q.every((x,j)=>x>=Math.min(v[i][j],v[(i+1)%6][j])-1e-8&&x<=Math.max(v[i][j],v[(i+1)%6][j])+1e-8));}
 for(const i of triples(6))ok(Math.abs(det(i.map(j=>L[j])))>1e-8);
 for(let i=0;i<3;i++)col(v[i],v[i+3],p.P);pt(aff(cross(line(v[0],v[3]),line(v[1],v[4]))),p.P);on('(0,0) ellipse (2 and 1)','空心点为切点','(V1)--(V4) (V2)--(V5) (V3)--(V6)');
}
name='steinerpencils';{
 const [s1,s2]=src[name].split('\\begin{scope}').slice(1),{A,B}=pts(s1),p=s1.match(/\\foreach \\x\/\\y\/\\i in \{([^}]+)\}/)[1].split(',').map(s=>s.split('/').slice(0,2).map(Number));ck(p.length,3);
 for(const [x,y] of p){const m=y/(x-A[0]),n=y/(x-B[0]);ck(x*x/4+y*y,1);ck(m*n,-.25);ck(n,-1/(4*m));pt(aff(cross([-m,1,m*A[0]],[-n,1,n*B[0]])),[x,y]);}
 pt(aff(cross([0,1,0],[1,0,-B[0]])),B);pt(aff(cross([1,0,-A[0]],[0,1,0])),A);
 for(const y of s2.match(/\\foreach \\y\/\\i in \{([^}]+)\}/)[1].split(',').map(s=>Number(s.split('/')[0]))){const m=y/(6-A[0]),n=y/(6-B[0]);ck(n,2*m);pt(aff(cross([-m,1,m*A[0]],[-n,1,n*B[0]])),[6,y]);}
 pt(cross([1,0,-A[0]],[1,0,-B[0]]),[0,4,0]);pt(cross([0,1,0],[0,1,0]),[0,0,0]);
 for(const [a,b,c,d] of [[2,1,3,4],[1,2,1,3],[-1,3,2,4],[1,1,0,2]])ck(det([[0,c/2,d/2],[c/2,0,-a/2],[d/2,-a/2,-b]]),-c*(a*d-b*c)/4);
 on('0\\leftrightarrow\\infty','m=n=0','(6,-2.9)--(6,2.9)','n=2m');
}
name='poleinfinity';{
 const {O}=pts(src[name]),M=[[.25,0,-.25],[0,1,-.5],[-.25,-.5,-.5]],pol=mul(M,h(O));pt(pol,[0,0,-1]);ok(det(M)!==0);pt(mul(M,[1,0,0]),[.25,0,-.25]);pt(mul(M,[0,1,0]),[0,1,-.5]);
 const ys=src[name].match(/\\foreach \\y in \{([^}]+)\}/)[1].split(',').map(Number),xs=src[name].match(/\\foreach \\x in \{([^}]+)\}/)[1].split(',').map(Number);
 const ellipse=p=>(p[0]-O[0])**2/4+(p[1]-O[1])**2;
 for(const y of ys){const a=[-.6,y],b=[2.6,y];ck(ellipse(a),1);ck(ellipse(b),1);pt(mid(a,b),[O[0],y]);ck(dot(mul(M,[1,0,0]),h(mid(a,b))));}
 for(const x of xs){const a=[x,-.3],b=[x,1.3];ck(ellipse(a),1);ck(ellipse(b),1);pt(mid(a,b),[x,O[1]]);ck(dot(mul(M,[0,1,0]),h(mid(a,b))));}
 const parabola=[[1,0,0],[0,0,-.5],[0,-.5,0]];ok(det(parabola)!==0);pt(mul(parabola,[0,1,0]),[0,0,-.5]);ck(dot([0,1,0],mul(parabola,[0,1,0])));on('\\ell_{X_\\infty}:x=1','\\ell_{Y_\\infty}:y=1/2','\\operatorname{pol}(O):z=0');
}
name='desarguesconverse';{
 const {A,B,C,U,V,W,P,X,Y,Z}=pts(src[name]);ok(Math.abs(det([h(A),h(B),h(C)]))>0);ok(Math.abs(det([h(U),h(V),h(W)]))>0);
 for(const [a,b,c,d,q] of [[A,B,U,V,X],[B,C,V,W,Y],[C,A,W,U,Z]]){col(a,b,q);col(c,d,q);pt(aff(cross(line(a,b),line(c,d))),q);ck(q[0]+4*q[1],4);}
 for(const [a,b] of [[A,U],[B,V],[C,W]])col(a,b,P);pt(aff(cross(line(A,U),line(B,V))),P);for(const p of [A,B,C,U,V,W])ok(Math.abs(p[0]+4*p[1]-4)>1e-8);col(X,Y,Z);on('x+4y=4','(A)--(Z) (U)--(Z)','dash dot,line width=1pt');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
