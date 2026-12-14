'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['voronoi','delaunaylift','delaunaydual','centerpoint','hamsandwich','convexprojection'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],norm=a=>dot(a,a),mid=(a,b)=>mul(add(a,b),.5),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},polar=(t,r)=>[r*Math.cos(t*Math.PI/180),r*Math.sin(t*Math.PI/180)],pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+)([:,])([-\d.]+)\);/g)].map(m=>[m[1],m[3]===':'?polar(+m[2],+m[4]):[+m[2],+m[4]]])),dist=(a,b)=>norm(sub(a,b));
function ray(O,P,a,b,c){ck(dist(O,a),dist(O,b));ck(dot(sub(P,O),sub(b,a)));for(const t of [0,.25,1,2,10]){const x=add(O,mul(sub(P,O),t));ck(dist(x,a),dist(x,b));ok(dist(x,a)<=dist(x,c)+1e-8);}}
name='voronoi';{
 const {A,B,C,O}=pts();ck(dist(O,A),dist(O,C));ck(dist(O,B),dist(O,C));for(const [p,a,b,c] of [[[0,-2.2],A,B,C],[[-3,2.1],A,C,B],[[3,2.1],B,C,A]])ray(O,p,a,b,c);for(const [x,a,b,c] of [[[-1.9,-1.45],A,B,C],[[1.9,-1.45],B,A,C],[[-.85,2.65],C,A,B]]){ok(dist(x,a)<dist(x,b));ok(dist(x,a)<dist(x,c));}on('(O)--(0,-2.2)','(O)--(-3,2.1)','(O)--(3,2.1)','right angle=O--M--B');
}
function det(M){if(M.length===1)return M[0][0];return M[0].reduce((s,x,i)=>s+(-1)**i*x*det(M.slice(1).map(r=>r.filter((_,j)=>j!==i))),0);}
name='delaunaylift';{
 const {A,B,C}=pts(),ext=src[name].match(/\\foreach \\x\/\\y in \{([^}]+)\}/)[1].split(',').map(x=>x.split('/').map(Number)),p=[A,B,C,...ext];for(const a of [A,B,C])ck(norm(a),1);for(const a of ext)ok(norm(a)>1);for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)for(let k=j+1;k<p.length;k++){ok(Math.abs(cross(sub(p[j],p[i]),sub(p[k],p[i])))>1e-8);for(let l=k+1;l<p.length;l++)ok(Math.abs(det([i,j,k,l].map(t=>[...p[t],norm(p[t]),1])))>1e-8);}on('实心：$z=1$；空心：$z>1$','(0,0) circle (1)');
}
name='delaunaydual';{
 const {O,A,B,C}=pts();for(const a of [A,B,C])ck(dist(a,O),1.6**2);for(const [t,a,b,c] of [[30,A,C,B],[150,A,B,C],[270,B,C,A]])ray(O,polar(t,2.25),a,b,c);ck(dist(A,B),dist(B,C));ck(dist(B,C),dist(C,A));on('right angle=O--M--C','OA=OB=OC','{30,150,270}');
}
name='centerpoint';{
 const {A,B,C,P}=pts();pt(P,mul(add(add(A,B),C),1/3));const p=[A,B,C];let min=6;for(let i=0;i<360;i++){const u=polar(i,1),n=2*p.filter(a=>dot(u,sub(a,P))>=-1e-9).length;ok(n>=2);min=Math.min(min,n);}ck(min,2);ck(2*p.filter(a=>a[1]>=0).length,2);on('\\lceil6/3\\rceil','\\mathrm{mult}');
}
name='hamsandwich';{
 const e=[...src[name].matchAll(/\\draw\[edge\] \(([-\d.]+),([-\d.]+)\) ellipse \[x radius=([-\d.]+),y radius=([-\d.]+)\]/g)].map(m=>m.slice(1).map(Number));ck(e.length,2);for(const [x,y,a,b] of e){ck(y);ok(a>0&&b>0);ok(x-a>=-3.6&&x+a<=3.3);const area=Math.PI*a*b;ck(area/2,Math.PI*a*b/2);for(let i=0;i<16;i++){const t=polar(i*22.5,1),p=[x+a*t[0],y+b*t[1]],q=[p[0],-p[1]];ck((p[0]-x)**2/a**2+(p[1]-y)**2/b**2,1);ck((q[0]-x)**2/a**2+(q[1]-y)**2/b**2,1);ck(p[1]+q[1]);}}on('( -1.9,0)'.replace(' ',''), '(1.8,0)', 'O_1','O_2','A_1/2','A_2/2');
}
name='convexprojection';{
 const {p,q,X,Y,T,B}=pts(),P=x=>[Math.min(3,Math.max(0,x[0])),Math.min(2,Math.max(0,x[1]))],R=x=>sub(x,P(x)),F=x=>norm(R(x))/2;pt(p,P(X));pt(q,P(Y));ck(dot(sub(X,p),sub(T,p)));ck(dot(sub(Y,q),sub(B,q)));ck(p[0]+p[1],5);ck(X[0]+X[1],7);for(const z of [[0,0],[0,2],[3,0],[3,2]]){ok(z[0]+z[1]<6);ok(dot(R(X),sub(z,p))<=0);ok(dot(R(Y),sub(z,q))<=0);}const samples=[X,Y,[0,0],[1.5,1],[-1,-2],[4,1],[2,5],[3,2]];for(const a of samples){for(const b of samples){const u=sub(P(a),P(b)),v=sub(a,b),r=sub(R(a),R(b));ok(norm(u)<=dot(u,v)+1e-9);ok(norm(u)+norm(r)<=norm(v)+1e-9);}for(let i=0;i<2;i++){const h=[0,0];h[i]=1e-7;ck((F(add(a,h))-F(sub(a,h)))/(2e-7),R(a)[i]);}}on('right angle=X--p--T','right angle=Y--q--B','x+y=5','x+y=6');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
