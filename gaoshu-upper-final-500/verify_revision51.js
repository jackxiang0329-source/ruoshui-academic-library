"use strict";
const count=(()=>{
// Finite independent tests, not substitutes for general proofs.
let checks=0;function ok(c,m){if(!c)throw Error(m);checks++;}
function close(a,b,tol=1e-10){return Math.abs(a-b)<=tol*Math.max(1,Math.abs(b));}
function simpson(f,a,b,n=200){let z=f(a)+f(b);for(let i=1;i<n;i++)z+=(i%2?4:2)*f(a+(b-a)*i/n);return z*(b-a)/(3*n);}
let A=0;
for(let N=1;N<=2000;N++){A+=Math.floor(Math.sqrt(N));if(N<=100||N%31===0){const s=Math.sqrt(N),m=Math.floor(s),u=s-m;ok(close(A,m*(N+1)-m*(m+1)*(2*m+1)/6),"layer count");ok(close(A,2*s**3/3-s*s/2+s*(5/6+u-u*u)+u**3/3-u*u/2-5*u/6),"oscillation formula");}}
for(const j of [100,1000,10000])for(const v of [0,.1,.3,.5,.9,1]){
 const N=v===1?(j+1)**2-1:j*j+Math.floor(2*j*v),s=Math.sqrt(N),u=s-Math.floor(s);
 ok(Math.abs(u-v)<2/j,"subsequence phase");
}
function fact(k){let v=1;for(let j=2;j<=k;j++)v*=j;return v;}
for(const l of [-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6])for(const isSin of [false,true]){
 if((isSin&&l!==0&&Math.abs(l)%2===0)||(!isSin&&Math.abs(l)%2===1))continue;
 let d=[isSin?0:1,isSin?l:0];
 for(let j=0;j<10;j++)d.push((j*j-l*l)*d[j]);
 for(const x of [-.9,-.5,0,.2,.7,.9]){const p=d.reduce((s,v,k)=>s+v*x**k/fact(k),0);ok(close(p,isSin?Math.sin(l*Math.asin(x)):Math.cos(l*Math.asin(x))),"polynomial identity");}
 if(l!==0){ok(d[Math.abs(l)]!==0,"leading derivative");ok(d.slice(Math.abs(l)+1).every(x=>x===0),"termination");}
}
for(let n=2;n<=30;n++){
 const alpha=Math.PI/(2*n),points=[0,...Array.from({length:n},(_,j)=>(2*j+1)*alpha),Math.PI];
 const sum=points.slice(1,-1).reduce((s,t)=>s+Math.sin(t),0);
 ok(close(sum,1/Math.sin(alpha)),"trig node sum");
 let val=0;for(let j=0;j<points.length-1;j++)val+=simpson(t=>Math.abs(Math.cos(n*t))*Math.sin(t),points[j],points[j+1]);
 ok(close(val,(2*n/Math.sin(alpha)-2)/(n*n-1),1e-8),"absolute integral");
}
for(const n of [20,50,100,200,500,1000]){
 const I=(2*n/Math.sin(Math.PI/(2*n))-2)/(n*n-1),v=n*n*(I-4/Math.PI);
 ok(Math.abs(v-(4/Math.PI+Math.PI/6-2))<.002,"second order coefficient");
}
return checks;
})();
console.log(count+' finite checks passed');
