// 第二十七轮：直接读取实际图源的坐标回归。
function audit(files){
 const coords=s=>Object.fromEntries([...s.matchAll(/\\coordinate \((\w+)\) at \(([-.\d]+),([-.\d]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
 const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,k)=>a.map(v=>v*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b));
 const line=(p,a,b)=>Math.abs(cross(sub(p,a),sub(b,a)))/dist(a,b);
 const pr=(p,a,b)=>{const u=sub(b,a);return add(a,mul(u,dot(sub(p,a),u)/dot(u,u)))};
 let counts={},max=0;
 function near(x,y,k,tol=1e-7){let e=Math.abs(x-y)/Math.max(1,Math.abs(x),Math.abs(y));if(!(e<tol))throw Error(k+" residual "+e);max=Math.max(max,e);counts[k]=(counts[k]||0)+1}
 let a=coords(files.selfpolar),b=coords(files.desargues),c=coords(files.miquel),d=coords(files.isodynamicaxis),e=coords(files.simsonangle);
 for(const [P,A,B] of [["P","A","B"],["P","C","D"],["Q","A","C"],["Q","B","D"],["T","A","D"],["T","B","C"]])near(line(a[P],a[A],a[B]),0,"selfpolar");
 for(const [P,Q] of [["P","Q"],["Q","T"],["T","P"]])near(dot(a[P],a[Q]),4,"selfpolar");
 for(const [P,A,B] of [["X","A","B"],["X","Ap","Bp"],["Y","B","C"],["Y","Bp","Cp"],["Z","C","A"],["Z","Cp","Ap"]])near(line(b[P],b[A],b[B]),0,"desargues");
 near(line(b.Y,b.X,b.Z),0,"desargues");
 for(const [O,ns] of [["U","AEFM"],["V","BFDM"],["W","CDEM"]])for(const n of ns.slice(1))near(dist(c[O],c[n]),dist(c[O],c[ns[0]]),"miquel");
 for(const p of [d.P,d.Q]){let w=[dist(d.B,d.C)*dist(p,d.A),dist(d.C,d.A)*dist(p,d.B),dist(d.A,d.B)*dist(p,d.C)];near(w[0],w[1],"axis");near(w[1],w[2],"axis");near(line(p,d.O,d.K),0,"axis")}
 near(dist(d.O,d.P)*dist(d.O,d.Q),4,"axis");
 for(const [p,...feet] of [["P","D","E","F"],["Q","Dp","Ep","Fp"]])feet.forEach((k,i)=>near(dist(e[k],pr(e[p],e["ABC"[(i+1)%3]],e["ABC"[(i+2)%3]])),0,"simson"));
 near(line(e.W,e.D,e.E),0,"simson");near(line(e.W,e.Dp,e.Ep),0,"simson");near(dot(sub(e.D,e.E),sub(e.Dp,e.Ep)),0,"simson");
 for(let j=1;j<=400;j++){let R=1+j%7*.2,A=[R*Math.cos(.2),R*Math.sin(.2)],B=[R*Math.cos(2.1),R*Math.sin(2.1)],k=1.15+j%13*.08,U=mul(sub(A,mul(B,k*k)),1/(1-k*k)),r=k*dist(A,B)/Math.abs(1-k*k);near(dot(U,U)-r*r,R*R,"orthogonal",1e-9);let T=[.4+Math.sin(j),.9+.05*(j%17)],P=[.1+.4*Math.cos(j),.3+.04*(j%13)],E=pr(P,[0,0],[2,0]),F=pr(P,[0,0],T);near(dist(E,F),Math.hypot(...P)*Math.abs(T[1])/Math.hypot(...T),"pedal",1e-9)}
 const A=[0,2],B=[-2,0],C=[0,-1],P=[-.7,0],E=[0,0];near(dist(A,E)/dist(E,C),line(A,B,P)/line(C,B,P),"perpendicular",1e-12);
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),max}
}
const fs=require('node:fs'),path=require('node:path');
const names=['selfpolar','desargues','miquel','isodynamicaxis','simsonangle'];
const files=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(__dirname,'figures',n+'.tex'),'utf8')]));
console.log(JSON.stringify(audit(files)));
