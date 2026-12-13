function audit(){
 const counts={},ck=(k,v)=>{if(!v)throw Error(k);counts[k]=(counts[k]||0)+1};
 const fact=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
 const C=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 for(let h=-4;h<=4;h++){
  let v=[1n];
  for(let n=0;n<=26;n++){
   let s=0n;for(let k=n%2;k<=n;k+=2){let j=(n-k)/2;s+=BigInt(h)**BigInt(k)*BigInt(k+1)*C(2*j+k+1,j)/BigInt(2*j+k+1)}
   ck("I695 Catalan spectral moment",(v[0]||0n)===s);
   let w=Array(v.length+1).fill(0n);for(let i=0;i<v.length;i++){if(i===0)w[0]+=BigInt(h)*v[i];else w[i-1]+=v[i];w[i+1]+=v[i]}v=w;
  }
 }
 function moment(h,N,k){let v=Array(N).fill(0n);v[0]=1n;for(let t=0;t<k;t++){let w=Array(N).fill(0n);w[0]+=BigInt(h)*v[0];for(let i=0;i<N;i++){if(i>0)w[i-1]+=v[i];if(i+1<N)w[i+1]+=v[i]}v=w}return v[0]}
 for(let h=-3;h<=3;h++)for(let N=1;N<=12;N++)for(let k=0;k<=2*N;k++)ck("I697 truncated spectral moment",moment(h,N+1,k)-moment(h,N,k)===(k===2*N?1n:0n));
 // independent determinant calculations with exact Bareiss elimination
 function det(A){A=A.map(r=>r.slice());if(!A.length)return 1n;let prev=1n,sgn=1n;for(let k=0;k<A.length-1;k++){if(!A[k][k]){let j=A.findIndex((r,i)=>i>k&&r[k]);if(j<0)return 0n;[A[k],A[j]]=[A[j],A[k]];sgn=-sgn}let pivot=A[k][k];for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=(A[i][j]*pivot-A[i][k]*A[k][j])/prev;for(let i=k+1;i<A.length;i++)A[i][k]=0n;prev=pivot}return sgn*A[A.length-1][A.length-1]}
 for(let n=1;n<=6;n++)for(let a=-3;a<=3;a++)for(let t=1;t<=4;t++){
  let x=Array.from({length:n+3},(_,i)=>BigInt(i-2)),mom=k=>x.reduce((s,y)=>s+y**BigInt(k),0n);
  let M=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>mom(i+j))),v=Array.from({length:n},(_,i)=>BigInt(a)**BigInt(i));
  let d=det(M),adj=0n;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){let minor=M.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));adj+=( (i+j)%2?-1n:1n)*v[i]*v[j]*det(minor)}
  let D=det(M.map((r,i)=>r.map((z,j)=>z+BigInt(t)*v[i]*v[j])));
  ck("I698 point mass Hankel ratio",D===d+BigInt(t)*adj);
 }
 // I679 direct polynomial generator symmetry in beta moments, denominators cleared via rational arithmetic.
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 const rat=(a,b=1n)=>{let g=gcd(a,b);return [a/g,b/g]};
 const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
 const mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]);
 const eq=(x,y)=>x[0]*y[1]===y[0]*x[1];
 for(let a=1;a<=4;a++)for(let b=1;b<=4;b++){
 let m=[rat(1n)];for(let k=1;k<=18;k++)m.push(mul(m[k-1],rat(BigInt(a+k-1),BigInt(a+b+k-1))));
 for(let j=0;j<=8;j++)for(let k=0;k<=8;k++){
 let l=k===0?rat(0n):add(mul(rat(BigInt(-k*(k+a-1))),m[j+k-1]),mul(rat(BigInt(k*(k+a+b-1))),m[j+k]));
 let r=j*k===0?rat(0n):mul(rat(BigInt(j*k)),add(m[j+k-1],mul(rat(-1n),m[j+k])));
 ck("I678 beta monomial energy",eq(l,r));
 }
 }
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0)}
}
console.log(JSON.stringify(audit()));
