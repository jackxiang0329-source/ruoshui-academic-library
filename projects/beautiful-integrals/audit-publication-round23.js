"use strict";
function audit(){const c={};function ck(k,v){if(!v)throw Error(k);c[k]=(c[k]||0)+1}
const B=BigInt;function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function q(a,b=1n){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
function add(a,b){return q(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function mul(a,b){return q(a[0]*b[0],a[1]*b[1])}
function div(a,b){return q(a[0]*b[1],a[1]*b[0])}
function eq(a,b){return a[0]===b[0]&&a[1]===b[1]}
function fact(n){let a=1n;for(let i=1;i<=n;i++)a*=B(i);return a}
function choose(n,k){return fact(n)/fact(k)/fact(n-k)}
for(let m=1;m<=10;m++)for(let a=1;a<=8;a++)for(let h=1;h<=4;h++)for(let k=0;k<=m;k++){let v=0n;for(let j=0;j<=m;j++)v+=(-1n)**B(j)*choose(m,j)*B(a+j*h)**B(k);ck("I821 finite cancellation",v===(k<m?0n:(-1n)**B(m)*fact(m)*B(h)**B(m)))}
function coeff(k,a){let p=q(1n);for(let j=0;j<k;j++)p=mul(p,q(B(2*j+1),2n));return div(mul(p,p),q(fact(k)*B(4*a)**B(k)))}
for(let d=1;d<=6;d++)for(let a=1;a<=5;a++)for(let h=0;h<=3;h++){let as=Array.from({length:d},(_,i)=>a+h*i),nu=q(B(d),2n),v=[q(1n),q(0n),q(0n)];for(let x of as){let w=[q(0n),q(0n),q(0n)];for(let n=0;n<=2;n++)for(let j=0;j<=n;j++)w[n]=add(w[n],mul(v[n-j],coeff(j,x)));v=w}
let S=q(0n),D=q(0n),P=q(0n);for(let i=0;i<d;i++){S=add(S,q(1n,B(as[i])));D=add(D,q(1n,B(as[i])**2n));for(let j=0;j<i;j++)P=add(P,q(1n,B(as[i]*as[j])))}
ck("I849 first density coefficient",eq(div(v[1],nu),div(S,mul(q(16n),nu))));
ck("I849 second density coefficient",eq(div(v[2],mul(nu,add(nu,q(1n)))),div(add(mul(q(9n),D),mul(q(2n),P)),mul(q(512n),mul(nu,add(nu,q(1n)))))))}
for(let A=-3;A<=3;A++)for(let C=-3;C<=3;C++)for(let alpha=-4;alpha<=4;alpha++)for(let tau=-4;tau<=4;tau++)for(let L=0;L<=4;L++){let a=B(A),b=B(C),x=B(alpha),y=B(tau),l=B(L);let v=b*x-y;ck("I839 diagonal polynomial",a*a*x*x+((b+l)*x-y)**2n===x*x*l*l+2n*x*v*l+a*a*x*x+v*v)}
for(let n=1;n<=12;n++)for(let m=1;m<=12;m++){let g=Number(gcd(B(n),B(m))),L=n*m/g;for(let shift=0;shift<L;shift++){let count=0;for(let k=0;k<L;k++)if(n*k%L===0&&((m*k+shift)%L===0))count++;let feasible=false;for(let k=0;k<L;k++)if(n*k%L===0&&(m*k+shift)%L===0){feasible=true;break}ck("I838 finite common-point multiplicity",count===(feasible?g:0))}}
return c}
const c=audit();console.log(JSON.stringify(c));console.log(Object.values(c).reduce((a,b)=>a+b,0)+' exact finite assertions passed');
