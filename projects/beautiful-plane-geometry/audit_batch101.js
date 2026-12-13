function audit(){
 let checks=0,exradius=0,acute=0,right=0,obtuse=0,schur=0,locus=0,valid=0,vertical=0,empty=0,flag=0;
 const ok=x=>{if(!x)throw Error("assertion "+checks);checks++},sign=x=>x>0n?1:x<0n?-1:0;
 for(let a=1n;a<=32n;a++)for(let b=1n;b<=32n;b++)for(let c=1n;c<=32n;c++){
  exradius++;const S=a*b+b*c+c*a,P=a*b*c,A=a*(b+c),B=b*(a+c),C=c*(a+b);
  ok(A+B>C&&B+C>A&&C+A>B);
  ok(A-B===c*(a-b));
  ok((B*B+C*C-A*A)*(S+a*a)===2n*B*C*(S-a*a));
  ok((A*A+C*C-B*B)*(S+b*b)===2n*A*C*(S-b*b));
  ok((A*A+B*B-C*C)*(S+c*c)===2n*A*B*(S-c*c));
  const m=a>b?(a>c?a:c):(b>c?b:c),g=S-m*m,angles=[B*B+C*C-A*A,A*A+C*C-B*B,A*A+B*B-C*C];
  const min=angles.reduce((u,v)=>u<v?u:v);ok(sign(g)===sign(min));if(g>0n)acute++;else if(!g)right++;else obtuse++;
  const x=b*c,y=c*a,z=a*b,disc=(x-y)**2n*(y-z)**2n*(z-x)**2n,discR=(a-b)**2n*(b-c)**2n*(c-a)**2n;
  ok(disc===P*P*discR); // for actual x,y,z divided by sqrt(S), the discriminant is disc/S^3
  ok(x+y+z===S&&x*y*z===P*P);
 }
 for(let x=1n;x<=30n;x++)for(let y=1n;y<=30n;y++)for(let z=1n;z<=30n;z++){
  schur++;const p=x+y+z,q=x*y+y*z+z*x,t=x*y*z,sorted=[x,y,z].sort((a,b)=>a>b?-1:a<b?1:0),[u,v,w]=sorted;
  const D=p**3n-4n*p*q+9n*t;
  ok(D===(u-v)**2n*(u+v-w)+w*(u-w)*(v-w));ok(D>=0n);ok((D===0n)===(x===y&&y===z));
  ok(4n*(p**3n-27n*t)-16n*(p*q-9n*t)===4n*D);
 }
 for(let r=1n;r<=20n;r++)for(let j=-25n;j<=25n;j++)for(let u=-30n;u<=30n;u++){
  locus++;const D=2n*(j+r),N=u*u+j*j-r*r;
  if(!D){ok(N===u*u);if(!N)vertical++;continue;}
  if(sign(D)===sign(N)){valid++;ok(u*u*D*D+(N-j*D)**2n===(N+r*D)**2n);}
  if(j< -r){empty++;ok(D<0n&&N>0n);}
  if(j>r)ok(D>0n&&N>0n);
  if(j===r)ok((N>0n)===(u!==0n));
 }
 for(let a=-5n;a<=5n;a++)for(let b=-5n;b<=5n;b++)for(let c=-5n;c<=5n;c++)for(let d=-5n;d<=5n;d++){
  flag++;const S=a+c-b-d,K=a*a+c*c-b*b-d*d;for(const p of [-3n,0n,4n])ok((p-a)**2n+(p-c)**2n-(p-b)**2n-(p-d)**2n===K-2n*p*S);
 }
 return {checks,exradius,acute,right,obtuse,schur,locus,valid,vertical,empty,flag};
}
console.log(JSON.stringify(audit()));
