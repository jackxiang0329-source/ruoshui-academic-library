'use strict';
const fs=require('node:fs'),path=require('node:path');
const names=['sylvestergallai','esmonotone','escupcap','primitivetriangle','pick','ehrhart2'];
const root=process.argv[2]||path.join(__dirname,'figures');
const src=Object.fromEntries(names.map(n=>[n,fs.readFileSync(path.join(root,n+'.tex'),'utf8')]));
let name='',counts={},max=0;
const ck=(a,b=0)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!Number.isFinite(e)||e>2e-7)throw Error(name+': '+a+' != '+b);counts[name]=(counts[name]||0)+1;max=Math.max(max,e);};
const ok=x=>ck(Number(x),1),on=(...s)=>ok(s.every(x=>src[name].includes(x))),sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],d=(a,b)=>Math.hypot(...sub(a,b)),pt=(a,b)=>{ck(a[0],b[0]);ck(a[1],b[1]);},pts=()=>Object.fromEntries([...src[name].matchAll(/\\coordinate \((\w+)\) at \(([-\d.]+),([-\d.]+)\);/g)].map(m=>[m[1],[+m[2],+m[3]]]));
function dp(a,sign){const l=a.map(()=>1);for(let j=0;j<a.length;j++)for(let i=0;i<j;i++)if(sign*(a[j]-a[i])>0)l[j]=Math.max(l[j],l[i]+1);return Math.max(...l);}
function longestBrute(a,sign){let max=0;for(let mask=1;mask<2**a.length;mask++){const b=a.filter((_,i)=>mask&(1<<i));if(b.every((x,i)=>!i||sign*(x-b[i-1])>0))max=Math.max(max,b.length);}return max;}
name='sylvestergallai';{
 const {H,P,Q,T}=pts(),v=sub(T,P),q=sub(Q,P),s=dot(q,v)/dot(v,v),D=P.map((x,i)=>x+s*v[i]);ck(dot(sub(P,H),sub(T,H)));ck(cross(sub(Q,H),sub(T,H)));ck(dot(sub(Q,D),v));ck(d(Q,D),d(P,H)*(d(T,H)-d(Q,H))/d(P,T));ok(d(Q,D)>0&&d(Q,D)<d(P,H));ok(s>0&&s<1);const R=src[name].match(/label=below:\$R\$\] at \(([-\d.]+),([-\d.]+)\)/).slice(1).map(Number);ck(cross(sub(R,H),sub(T,H)));ok(d(Q,H)<d(R,H)&&d(R,H)<d(T,H));on('right angle=P--H--Q','right angle=Q--D--T','QD<PH=d');
}
name='esmonotone';{
 const a=src[name].match(/\\foreach \\x\/\\y in \{([^}]+)\}/)[1].split(',').map(s=>s.split('/').map(Number));ck(a.length,9);ck(new Set(a.map(x=>x[1])).size,9);for(let i=0;i<a.length;i++)ck(a[i][0],i+1);const seq=a.map(x=>x[1]);for(const sign of [1,-1]){ck(dp(seq,sign),longestBrute(seq,sign));ok(dp(seq,sign)>=4);}for(const [idx,sign] of [[[1,3,5,7],1],[[0,2,4,6],-1]])for(let i=1;i<idx.length;i++)ok(sign*(seq[idx[i]]-seq[idx[i-1]])>0);
 const b=[];for(let j=0;j<3;j++)for(let i=1;i<=3;i++)b.push(3*j+4-i);ck(new Set(b).size,9);for(const sign of [1,-1]){ck(dp(b,sign),3);ck(longestBrute(b,sign),3);}on('3*\\j+4-\\i','最长子列均长3');
 for(let m=2;m<=5;m++)for(let n=2;n<=5;n++){const a=[];for(let j=0;j<m-1;j++)for(let i=n-1;i>=1;i--)a.push(j*(n-1)+i);ck(a.length,(m-1)*(n-1));ck(dp(a,1),m-1);ck(dp(a,-1),n-1);}
}
name='escupcap';{
 const groups=[...src[name].matchAll(/\\foreach \\p in \{([^}]+)\}/g)].map(m=>[...m[1].matchAll(/\(([-\d.]+),([-\d.]+)\)/g)].map(x=>[+x[1],+x[2]]));ck(groups.length,2);for(const [j,p] of groups.entries()){ck(p.length,5);const slopes=[];for(let i=1;i<p.length;i++){ok(p[i][0]>p[i-1][0]);slopes.push((p[i][1]-p[i-1][1])/(p[i][0]-p[i-1][0]));}for(let i=1;i<slopes.length;i++)ok((j?-1:1)*(slopes[i]-slopes[i-1])>0);for(let a=0;a<5;a++)for(let b=a+1;b<5;b++)for(let c=b+1;c<5;c++)ok((j?-1:1)*cross(sub(p[b],p[a]),sub(p[c],p[a]))>0);}on('杯：斜率递增','帽：斜率递减');
}
name='primitivetriangle';{
 const {O,A,B,C}=pts(),u=sub(A,O),v=sub(B,O),D=cross(u,v);ck(Math.abs(D),1);pt(C,A.map((x,i)=>x+B[i]-O[i]));ck(Math.abs(D)/2,.5);let tri=0,half=0;for(let x=-1;x<=4;x++)for(let y=-1;y<=4;y++){const p=sub([x,y],O),a=cross(p,v)/D,b=cross(u,p)/D;if(a>=0&&b>=0&&a+b<=1)tri++;if(a>=0&&a<1&&b>=0&&b<1)half++;}ck(tri,3);ck(half,1);on('S=1/2','u+v');
 for(const [u,v] of [[[2,0],[0,3]],[[3,1],[1,2]],[[2,1],[-1,2]],[[1,2],[1,1]]]){const D=cross(u,v);let n=0;for(let x=-6;x<=6;x++)for(let y=-6;y<=6;y++){const a=cross([x,y],v)/D,b=cross(u,[x,y])/D;if(a>=0&&a<1&&b>=0&&b<1)n++;}ck(n,Math.abs(D));}
}
function rect(w,h,hole,k){let B=0,I=0,excluded=0;for(let x=0;x<=w*k;x++)for(let y=0;y<=h*k;y++){if(x===0||y===0||x===w*k||y===h*k){B++;continue;}if(hole){const [a,b,c,e]=hole.map(x=>x*k);if(x>=a&&x<=c&&y>=b&&y<=e){if(x===a||x===c||y===b||y===e)B++;else excluded++;continue;}}I++;}return {B,I,excluded};}
name='pick';{
 for(const [w,h,hole,S,B,I] of [[4,3,null,12,14,6],[6,5,[2,1,4,3],26,30,11]]){const r=rect(w,h,hole,1);ck(r.B,B);ck(r.I,I);ck(r.excluded,hole?1:0);ck(r.I+r.B/2-1+Number(!!hole),S);for(let k=1;k<=8;k++){const a=rect(w,h,hole,k);ck(a.B,k*B);ck(a.I,S*k*k-B*k/2+1-Number(!!hole));ck(a.B+a.I,S*k*k+B*k/2+1-Number(!!hole));}}on('I=6,\\ B=14,\\ S=12','I=11,\\ B=30,\\ S=26','(3,2) circle (2pt)','rectangle ++(.11,.11)');
}
name='ehrhart2';{
 for(let n=1;n<=20;n++){let B=0,I=0;for(let x=0;x<=2*n;x++)for(let y=0;y<=2*n;y++){if(x+y>2*n)continue;if(!x||!y||x+y===2*n)B++;else I++;}ck(B,6*n);ck(I,2*n*n-3*n+1);ck(B+I,2*n*n+3*n+1);ck(I,2*(-n)**2+3*(-n)+1);}on('L(1)=6,\\ I(1)=0','L(2)=15,\\ I(2)=3','rectangle ++(.11,.11)');
}
console.log(JSON.stringify({counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxNormalizedResidual:max,tolerance:2e-7}));
