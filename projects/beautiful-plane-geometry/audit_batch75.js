// 第75轮：焦点垂足、切线有向乘积、抛物线反射及共焦交点的精确整数回归。
function audit(){
 let n=0;const ck=b=>{if(!b)throw Error("断言 "+(n+1));n++};
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
 const norm=a=>dot(a,a);
 let ellipse=0,hyperbola=0,excluded=0,parabola=0,confocal=0;
 // a,b,c integral Pythagorean triples; H=(a*C/L,a*S/L).
 for(const [a,b,c,sign] of [[5n,3n,4n,1n],[13n,5n,12n,1n],[4n,3n,5n,-1n],[3n,4n,5n,-1n],[12n,5n,13n,-1n]]){
  for(const [j,k] of [...Array.from({length:17},(_,i)=>[BigInt(i-8),1n]),[1n,3n],[-1n,3n],[1n,2n],[-1n,2n],[0n,1n],[1n,0n]]){
   const L=j*j+k*k,C=k*k-j*j,S=2n*j*k,H=[a*C,a*S],F=[c*L,0n];
   const N=H.map((x,i)=>x-F[i]),h=dot(N,H),N2=norm(N);
   ck(norm(H)===a*a*L*L);ck(N2>0n);
   ck(h*h===L*L*(a*a*N[0]**2n+sign*b*b*N[1]**2n));
   // signed distance product, after clearing normal and coordinate denominators
   ck((c*L*N[0]-h)*(-c*L*N[0]-h)===sign*b*b*L*L*N2);
   if(h===0n){ck(sign===-1n);ck(a*a*N[0]**2n===b*b*N[1]**2n);excluded++;continue}
   // Recover finite contact T=(a²*Nx*L/h, sign*b²*Ny*L/h).
   const T=[a*a*N[0]*L,sign*b*b*N[1]*L];
   ck(b*b*T[0]**2n+sign*a*a*T[1]**2n===a*a*b*b*h*h);
   ck(dot(N,T)*L===h*h);ck(dot(N,[H[0]*h-T[0]*L,H[1]*h-T[1]*L])===0n);
   // geometric reconstruction on G+2sH with s=(a²-c²)L²/(2h).
   ck(T[0]===-c*h+(a*a-c*c)*L*H[0]);ck(T[1]===(a*a-c*c)*L*H[1]);
   if(sign===1n){ck(h>0n);ck((a*a-c*c)*L*L>0n&&(a*a-c*c)*L*L<2n*h);ellipse++}
   else{ck(h>0n||(a*a-c*c)*L*L<2n*h);hyperbola++}
  }
 }
 // explicit excluded feet: H=(a²/c, ±ab/c), each asymptote.
 for(const [a,b,c] of [[4n,3n,5n],[3n,4n,5n],[12n,5n,13n]])for(const s of [-1n,1n]){
  const H=[a*a,s*a*b],N=[a*a-c*c,s*a*b];
  ck(norm(H)===a*a*c*c);ck(dot(H,N)===0n);ck(a*a*N[0]**2n===b*b*N[1]**2n);
 }
 // parabola: focus image D, two-way reflection, parameter-line discriminant.
 for(let a=1n;a<=5n;a++){
  for(let t=-9n;t<=9n;t++){
   const T=[a*t*t,2n*a*t],F=[a,0n],D=[-a,2n*a*t],N=[1n,-t],U=T.map((x,i)=>x-F[i]),V=T.map((x,i)=>x-D[i]);
   ck(norm(U)===norm(V));ck(V[0]>0n&&V[1]===0n);
   ck(U.every((x,i)=>norm(N)*x-2n*dot(U,N)*N[i]===norm(N)*V[i]));
   ck(dot(N,[F[0]+D[0],F[1]+D[1]])+2n*a*t*t===0n);
   parabola++;
  }
  for(let x=-5n;x<=5n;x++)for(let y=-5n;y<=5n;y++)ck((y*y-4n*a*x)===((x-a)**2n+y*y-(x+a)**2n));
 }
 // confocal intersection squared coordinates, cleared denominators.
 for(let A=3n;A<=12n;A++)for(let B=1n;B<A;B++)for(let l=-2n;l<B;l++)for(let m=B+1n;m<A;m++){
  const d=A-B,X=(A-l)*(A-m),Y=(B-l)*(m-B);
  ck(X>0n&&Y>0n);
  ck(X*(B-l)+Y*(A-l)===d*(A-l)*(B-l));
  ck(X*(B-m)+Y*(A-m)===d*(A-m)*(B-m));
  ck(X*(B-l)*(B-m)+Y*(A-l)*(A-m)===0n);
  confocal++;
 }
 return {assertions:n,ellipse,hyperbola,excluded,parabola,confocal};
}
console.log(audit());
