"use strict";
function verify(){
let count=0;const ok=x=>{if(!x)throw Error("check "+count);count++};const eq=(a,b)=>ok(a===b);const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
const inside=(p,a,b,c)=>{const z=[cross(a,b,p),cross(b,c,p),cross(c,a,p)];return z.every(x=>x>0)||z.every(x=>x<0)};
for(let a=1;a<=7;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=1;d<=7;d++){
 const det=a*d-b*c;if(det===0)continue;let N=0;
 for(let x=Math.min(0,a,c,a+c);x<=Math.max(0,a,c,a+c);x++)for(let y=Math.min(0,b,d,b+d);y<=Math.max(0,b,d,b+d);y++){
 const p=d*x-c*y,q=a*y-b*x;if(det>0?p>=0&&p<det&&q>=0&&q<det:p<=0&&p>det&&q<=0&&q>det)N++;
 }eq(N,Math.abs(det));
}
for(let a=3;a<=9;a++)for(let b=3;b<=8;b++)for(let n=1;n<=4;n++){
 let I=0,B=0;for(let x=0;x<=a*n;x++)for(let y=0;y<=b*n;y++){if(x>n&&x<(a-1)*n&&y>n&&y<(b-1)*n)continue;const outer=x===0||x===a*n||y===0||y===b*n;const hole=(x===n||x===(a-1)*n)&&y>=n&&y<=(b-1)*n||(y===n||y===(b-1)*n)&&x>=n&&x<=(a-1)*n;if(outer||hole)B++;else I++}
 const S=a*b-(a-2)*(b-2),B0=2*(a+b)+2*(a+b-4);eq(B,n*B0);eq(I,S*n*n-B0*n/2);eq(I+B,S*n*n+B0*n/2);
 // regular grid triangulation excluding rectangular hole
 const T=2*S*n*n,E=(3*T-B)/2;eq(T,2*I+B);eq(E-T+1,I+1);
}
for(let a=1;a<=12;a++)for(let b=0;b<=Math.floor(a/2);b++)for(let c=a;c<=a+5;c++){
 const U=a*a,V=b*b+c*c;let min=Infinity,ind=Infinity;
 for(let m=-6;m<=6;m++)for(let n=-6;n<=6;n++){if(!m&&!n)continue;const z=(m*a+n*b)**2+(n*c)**2;min=Math.min(min,z);if(n)ind=Math.min(ind,z)}
 eq(min,U);eq(ind,V);ok(3*U*U<=4*a*a*c*c);
}
for(let a=1;a<=7;a++)for(let b=1;b<=6;b++){
 // lattice right triangle x/a+y/b<=1; compute Minkowski sums independently
 const P=[];for(let x=0;x<=a;x++)for(let y=0;y<=b;y++)if(b*x+a*y<=a*b)P.push([x,y]);let sums=new Set(["0,0"]);
 for(let n=1;n<=4;n++){const next=new Set();for(const z of sums){const [x,y]=z.split(",").map(Number);for(const [u,v] of P)next.add(`${x+u},${y+v}`)}sums=next;let N=0;for(let x=0;x<=n*a;x++)for(let y=0;y<=n*b;y++)if(b*x+a*y<=n*a*b){ok(sums.has(`${x},${y}`));N++}eq(sums.size,N)}
}
const p=[[0,0],[8,0],[0,8],[1,1],[1,2]];let C=0,H=0;
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)for(let k=j+1;k<5;k++){ok(cross(p[i],p[j],p[k])!==0);for(let l=0;l<5;l++)if(l!==i&&l!==j&&l!==k&&inside(p[l],p[i],p[j],p[k]))H++}
for(let i=0;i<5;i++){const q=p.filter((_,j)=>i!==j);if(!q.some((x,j)=>inside(x,...q.filter((_,k)=>j!==k))))C++}eq(C,1);eq(H,4);eq(C+H,5);
return count;
}
console.log(`round115: ${verify()} checks passed`);
