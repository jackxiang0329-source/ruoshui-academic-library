// 折弦的独立投影、反射、等长及端点检查；同心圆链间距回归。
let count=0;
const check=b=>{if(!b)throw Error('failed assertion '+count);count++};
const near=(a,b)=>check(Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<=1e-9*Math.max(1,Math.abs(a),Math.abs(b)));
const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(a,t)=>a.map(x=>x*t),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),len=a=>Math.hypot(...a),dist=(a,b)=>len(sub(a,b));
const pt=t=>[Math.cos(t),Math.sin(t)];
for(let total=5;total<360;total+=5)for(let j=1;j<=12;j++){
 const arc=total*Math.PI/180,b=arc*(.5+j/26),A=pt(0),B=pt(b),C=pt(arc),M=pt(arc/2),v=sub(B,A),L=len(v),l=dist(B,C);
 check(L>l);const t=dot(sub(M,A),v)/dot(v,v),F=add(A,mul(v,t)),E=add(B,mul(v,l/L));
 check(t>0&&t<1);near(dist(A,F),dist(F,B)+l);near(dist(A,F),(L+l)/2);near(dist(M,A),dist(M,E));near(dot(sub(M,F),v),0);near(dist(F,A),dist(F,E));
 const axis=sub(M,B),Cref=add(B,sub(mul(axis,2*dot(sub(C,B),axis)/dot(axis,axis)),sub(C,B)));near(dist(Cref,E),0);
 const mid=pt(arc/2);near(dist(A,mid),dist(mid,C));
}
for(let n=3;n<=64;n++){
 const q=Math.sin(Math.PI/n),R=1+q,r=1-q;
 near((R-r)/(R+r),q);
 const vertices=Array.from({length:n},(_,j)=>pt(j*2*Math.PI/n));
 for(let j=0;j<n;j++)for(let k=j+1;k<n;k++)check(dist(vertices[j],vertices[k])>=2*q-1e-12);
}
console.log(`round120: ${count} comparisons passed`);
