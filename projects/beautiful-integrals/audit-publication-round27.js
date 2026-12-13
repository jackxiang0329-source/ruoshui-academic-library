"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}if(b===0n)throw Error("zero denominator");let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function neg(a){return[-a[0],a[1]]}function sub(a,b){return add(a,neg(b))}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function div(a,b){return q(a[0]*b[1],a[1]*b[0])}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function cmp(a,b){let z=a[0]*b[1]-a[1]*b[0];return z<0n?-1:z>0n?1:0}
function sq(x){return mul(x,x)}function cube(x){return mul(sq(x),x)}const one=q(1n),zero=q(0n);
for(let a=1;a<=4;a++)for(let b=a+2;b<=a+8;b++)for(let x=a+1;x<b;x++)for(let i=1;i<=4;i++)for(let j=1;j<=4;j++){
 let masses=[q(B(i),B(i+j+1)),q(B(j),B(i+j+1)),q(1n,B(i+j+1))],xs=[a,x,b].map(B).map(v=>q(v));
 let E=f=>xs.reduce((z,t,k)=>add(z,mul(masses[k],f(t))),zero);
 let m=E(v=>v),s=E(sq),A=q(B(a)),D=q(B(b));
 let t=div(sub(s,mul(A,m)),sub(m,A)),u=div(sub(mul(D,m),s),sub(D,m));
 let w=div(sub(m,A),sub(t,A)),z=div(sub(D,m),sub(D,u));
 for(let shift of [-a+1,0,1,3]){let h=q(B(shift)),ac=add(A,h),bc=add(D,h),tc=add(t,h),uc=add(u,h),actual=E(v=>div(one,add(v,h)));
 let upper=add(div(sub(one,w),ac),div(w,tc)),lower=add(div(z,uc),div(sub(one,z),bc));
 let ug=E(v=>div(mul(sub(v,A),sq(sub(v,t))),mul(mul(ac,sq(tc)),add(v,h))));
 let lg=E(v=>div(mul(sub(D,v),sq(sub(v,u))),mul(mul(bc,sq(uc)),add(v,h))));
 ck("I986 shifted upper gap",eq(sub(upper,actual),ug)&&cmp(ug,zero)>=0);ck("I986 shifted lower gap",eq(sub(actual,lower),lg)&&cmp(lg,zero)>=0)}
}
for(let M=2;M<=12;M++)for(let k=0;k<=20;k++){
 let L=q(1n,B(M)),m=add(div(L,q(2n)),mul(sub(one,L),q(B(k),20n))),u=div(mul(L,sub(sub(one,div(L,q(2n))),m)),sub(one,L)),v=sub(L,u);
 let lo=sub(m,div(L,q(2n))),hi=add(lo,L),tail=sub(one,v);
 let Emid=div(sub(sq(hi),sq(lo)),mul(q(2n),L)),Eedge=div(add(sq(u),sub(one,sq(tail))),mul(q(2n),L));
 ck("I988 means",eq(Emid,m)&&eq(Eedge,m));
 let vm=sub(div(sub(cube(hi),cube(lo)),mul(q(3n),L)),sq(m));
 let ve=sub(div(add(cube(u),sub(one,cube(tail))),mul(q(3n),L)),sq(m));
 ck("I988 variance bounds",eq(vm,div(sq(L),q(12n)))&&cmp(ve,vm)>=0)}
for(let t=1;t<=20;t++)for(let n=2;n<=12;n++){let x=Array.from({length:n},(_,i)=>B((i*i+3*t*i+t)%19-9)),y=Array.from({length:n},(_,i)=>B((5*i*i+t*i+2*t)%23-11));
 let mat=x.map((a,i)=>y.map((b,j)=>a*b+B((i+2*j+t)%7)));
 let total=mat.flat().reduce((s,v)=>s+v,0n),sumSq=mat.flat().reduce((s,v)=>s+v*v,0n),row=mat.map(r=>r.reduce((s,v)=>s+v,0n)),col=y.map((_,j)=>mat.reduce((s,r)=>s+r[j],0n)),N=B(n);
 let variance=sub(q(sumSq,N*N),sq(q(total,N*N)));
 let first=q(row.reduce((s,v)=>s+v*v,0n),N**3n),second=q(col.reduce((s,v)=>s+v*v,0n),N**3n);
 let cond=sub(q(sumSq,N*N),second),meanvar=sub(second,sq(q(total,N*N)));
 ck("I981 total variance identity",eq(variance,add(cond,meanvar))&&cmp(first,zero)>=0)
}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
