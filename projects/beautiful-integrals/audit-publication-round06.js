function audit(){
 const C={};const ck=(k,v)=>{if(!v)throw Error(k);C[k]=(C[k]||0)+1};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 function Q(a,b=1){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sub=(a,b)=>add(a,Q(-b[0],b[1])),pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n)),sum=a=>a.reduce(add,Q(0));
 const fact=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z},bin=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const B=[Q(1)];for(let n=1;n<=14;n++)B.push(div(Q(-sum(B.map((v,j)=>mul(Q(bin(n+1,j)),v)))[0],sum(B.map((v,j)=>mul(Q(bin(n+1,j)),v)))[1]),Q(n+1)));
 const BP=(n,x)=>sum(Array.from({length:n+1},(_,j)=>mul(mul(Q(bin(n,j)),B[j]),pow(x,n-j))));
 for(let n=0;n<=12;n++)for(let x=-3;x<=3;x++){
  ck("I144 Bernoulli difference",eq(sub(BP(n+1,Q(x+1)),BP(n+1,Q(x))),mul(Q(n+1),pow(Q(x),n))));
  for(const p of [2,3,5])for(const r of [1,2]){
   const N=p**r,avg=Q(Array.from({length:N},(_,j)=>BigInt(x+j)**BigInt(n)).reduce((a,b)=>a+b,0n),N);
   ck("I144 finite shifted mean",eq(avg,div(sub(BP(n+1,Q(x+N)),BP(n+1,Q(x))),Q((n+1)*N))));
  }
 }
 for(let n=1;n<=12;n++)for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++){
  const lhs=sum(Array.from({length:n+1},(_,j)=>mul(Q(bin(n,j)),mul(BP(j,Q(x)),BP(n-j,Q(y))))));
  const u=Q(x+y),rhs=sub(mul(Q(n*(x+y-1)),BP(n-1,u)),mul(Q(n-1),BP(n,u)));
  ck("I147 Bernoulli convolution",eq(lhs,rhs));
 }
 for(let w=3;w<=12;w++)for(let n=2;n<=12;n++)for(let m=1;m<n;m++){
  const lhs=sum(Array.from({length:w-2},(_,j)=>Q(1,BigInt(n)**BigInt(j+2)*BigInt(m)**BigInt(w-j-2))));
  const rhs=div(sub(Q(1,BigInt(n)*BigInt(m)**BigInt(w-2)),Q(1,BigInt(n)**BigInt(w-1))),Q(n-m));
  ck("I157 finite geometric identity",eq(lhs,rhs));
 }
 for(let p=1;p<=5;p++)for(let q=1;q<=5;q++)for(let x=1;x<=4;x++)for(let y=1;y<=4;y++){
  let rhs=Q(0);
  for(let i=0;i<p;i++)rhs=add(rhs,Q(bin(q-1+i,i),BigInt(x+y)**BigInt(q+i)*BigInt(x)**BigInt(p-i)));
  for(let j=0;j<q;j++)rhs=add(rhs,Q(bin(p-1+j,j),BigInt(x+y)**BigInt(p+j)*BigInt(y)**BigInt(q-j)));
  ck("I166 partial fraction",eq(rhs,Q(1,BigInt(x)**BigInt(p)*BigInt(y)**BigInt(q))));
 }
 // Shuffle coefficients independently enumerate the positions of the first word.
 for(let p=2;p<=6;p++)for(let q=2;q<=6;q++){
  const hist={};function walk(i,j,w){if(i===p&&j===q){let a=w.indexOf("1")+1;hist[a]=(hist[a]||0n)+1n;return}if(i<p)walk(i+1,j,w+(i===p-1?"1":"0"));if(j<q)walk(i,j+1,w+(j===q-1?"1":"0"))}
  walk(0,0,"");
  for(let a=2;a<p+q;a++){const i=a-q,j=a-p;let expected=0n;if(i>=0&&i<p)expected+=bin(q-1+i,i);if(j>=0&&j<q)expected+=bin(p-1+j,j);ck("I159 shuffle coefficient",(hist[a]||0n)===expected)}
 }
 return {counts:C,total:Object.values(C).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(audit()));
