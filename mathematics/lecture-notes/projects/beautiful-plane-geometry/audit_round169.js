'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['cubedoubling','circlesquaring','gausswantzel','nivencos','pentagongolden','peaucellier'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,t)=>a.map(v=>v*t),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},polar=(t,r)=>[r*Math.cos(t*Math.PI/180),r*Math.sin(t*Math.PI/180)];
name='cubedoubling';{
 const x=Math.cbrt(2);ck(x*x*x,2);ck(2*x/2,x);for(const r of [-2,-1,1,2])ok(r**3!==2);on('2*pow(2,1/3)','目标长度，非尺规作图结果');
 for(let a=1;a<=30;a++)for(let b=1;b<=30;b++){if(gcd(a,b)!==1)continue;const cube=n=>Math.round(Math.cbrt(n))**3===n;let found=false;for(let u=1;u<=4;u++)for(let v=1;v<=4;v++)if(gcd(u,v)===1&&b*u**3===a*v**3)found=true;ck(Number(found),Number(cube(a)&&cube(b)));}
}
name='circlesquaring';{
 const r=+src[name].match(/circle \(([-\d.]+)\)/)[1],a=.6*Math.sqrt(Math.PI);ck(2*a/r,Math.sqrt(Math.PI));ck((2*a)**2,Math.PI*r*r);for(const t of [.1,.5,1,2,10])ck((t*Math.sqrt(Math.PI))**2,Math.PI*t*t);on('.6*sqrt(pi)','理论目标','不可尺规作');
}
name='gausswantzel';{
 const phi=n=>Array.from({length:n},(_,k)=>k+1).filter(k=>gcd(k,n)===1).length;
 const power2=n=>n>0&&Number.isInteger(Math.log2(n));
 const rule=n=>{while(n%2===0)n/=2;for(const p of [3,5,17,257,65537])if(n%p===0){n/=p;if(n%p===0)return false;}return n===1;};
 for(let n=3;n<=500;n++)ck(Number(power2(phi(n))),Number(rule(n)));
 for(const n of [5,7]){const p=Array.from({length:n},(_,i)=>polar(90+360*i/n,1.45));for(let i=0;i<n;i++){ck(d(p[i],[0,0]),1.45);ck(d(p[i],p[(i+1)%n]),2*1.45*Math.sin(Math.PI/n));}ck(phi(n),n-1);}on('5/0,7/3.6','\\varphi(5)=4','\\varphi(7)=6','不可尺规作');
}
name='nivencos';{
 const angles=src[name].match(/\\foreach \\t\/\\lab in \{([^}]+)\}/)[1].split(',').map(s=>+s.split('/')[0]);ck(angles.length,5);for(let i=0;i<5;i++)ck(Math.cos(angles[i]*Math.PI/180),[1,.5,0,-.5,-1][i]);on('\\theta/\\pi,\\ \\cos\\theta\\in\\mathbb Q','\\Rightarrow\\ 2\\cos\\theta\\in\\mathbb Z');
 let p=[2n],q=[0n,1n];const evalAt=(a,u,v)=>a.reduce((s,c,i)=>s+c*u**BigInt(i)*v**BigInt(a.length-1-i),0n);
 for(let k=1;k<=20;k++){ck(q.length,k+1);ok(q[k]===1n);for(let v=2;v<=8;v++)for(let u=-2*v;u<=2*v;u++)if(gcd(u,v)===1)ok(evalAt(q,BigInt(u),BigInt(v))!==2n*BigInt(v)**BigInt(k));const r=[0n,...q];for(let i=0;i<p.length;i++)r[i]-=p[i];p=q;q=r;}
 for(let n=1;n<=24;n++)for(let j=0;j<n;j++){const x=2*Math.cos(2*Math.PI*j/n);let a=2,b=x;for(let k=1;k<n;k++)[a,b]=[b,x*b-a];ck(b,2);}
}
name='pentagongolden';{
 const p=[...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+):([-\d.]+)\);/g)].map(m=>polar(+m[2],+m[3]));ck(p.length,5);const s=d(p[0],p[1]),D=d(p[0],p[2]),phi=(1+Math.sqrt(5))/2;ck(D/s,phi);ck(D*D,s*s+s*D);
 for(let i=0;i<5;i++){const [a,b,c,e]=[0,1,2,3].map(j=>p[(i+j)%5]),u=sub(c,a),v=sub(e,b),t=cross(sub(b,a),v)/cross(u,v),P=add(a,mul(u,t));ok(t>0&&t<1);ck(cross(sub(P,b),v));ck(d(a,P),s);ck(d(P,c),s/phi);ck(d(a,c)/d(a,P),phi);ck(d(b,P),s/phi);ck(d(P,e),s);}on('AC/AP=AP/PC=\\phi','s/\\phi');
}
name='peaucellier';{
 const p=Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));const {O,A,B,P,Q,M}=p,l=d(O,A),m=d(A,P),K=l*l-m*m;ck(d(O,B),l);for(const [a,b] of [[A,P],[P,B],[B,Q],[Q,A]])ck(d(a,b),m);pt(mul(add(A,B),.5),M);pt(mul(add(P,Q),.5),M);ck(dot(sub(A,B),sub(P,Q)));ck(d(O,P)*d(O,Q),K);ck(K,8);on('(1,0) circle (1)','(4,-1.45)--(4,1.45)','right angle=Q--M--A');
 for(const [l,m] of [[Math.sqrt(10),Math.sqrt(2)],[3,1],[5,4]]){const K=l*l-m*m;for(let j=1;j<40;j++){const p=l-m+2*m*j/40;if(Math.abs(p-Math.sqrt(K))<1e-10)continue;const u=(p*p+K)/(2*p),h=Math.sqrt(l*l-u*u),q=K/p;ok(h>0);ok(Math.abs(p-q)>1e-10);ck(Math.hypot(u,h),l);ck(Math.hypot(u-p,h),m);ck(Math.hypot(u-q,h),m);ck(p*q,K);}for(const p of [l-m,l+m]){const u=(p*p+K)/(2*p);ck(l*l-u*u);}ck(K/Math.sqrt(K),Math.sqrt(K));}
 for(let t=-20;t<=20;t++){const a=t*Math.PI/180,p=mul([Math.cos(a),Math.sin(a)],2*Math.cos(a));ok(d(p,O)>l-m&&d(p,O)<l+m);ck(d(p,[1,0]),1);const q=mul(p,K/d(p,O)**2);ck(q[0],4);ck(dot(p,q),K);}
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
