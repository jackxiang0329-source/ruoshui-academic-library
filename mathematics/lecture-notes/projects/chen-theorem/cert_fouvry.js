'use strict';
// 强分布水平数值组合证书；仅验证积分，不验证外引定理的应用。
function strongCertificate(){
 const Q=10n**15n,H=1048576,HH=BigInt(H),N=524288n;
 const ceil=(a,b)=>{if(a<0n||b<=0n)throw Error("range");return (a+b-1n)/b};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 function logI(p,q){
   assert(p>=q&&q>0n,"log domain");let v=p-q,w=p+q,lo=0n,hi=0n,pl=Q*v/w,ph=ceil(Q*v,w),zl=v*v,zw=w*w;
   for(let k=1n;k<=39n;k+=2n){lo+=2n*pl/k;hi+=ceil(2n*ph,k);pl=pl*zl/zw;ph=ceil(ph*zl,zw)}
   hi+=ceil(2n*ph*zw,41n*(zw-zl));return [lo,hi]
 }
 let Aup=new BigInt64Array(6*H+1),al=new BigInt64Array(6*H+1),au=new BigInt64Array(6*H+1),AL=new BigInt64Array(6*H+1);
 function put(arr,i,v){assert(v>=0n&&v<(1n<<63n),"storage overflow");arr[i]=v}
 for(let i=0;i<=6*H;i++){
   if(i<=3*H)AL[i]=Aup[i]=Q;
   else{put(AL,i,AL[i-1]+al[i-H-1]/BigInt(i-H));put(Aup,i,Aup[i-1]+ceil(au[i-H],BigInt(i-H-1)))}
   if(i<=2*H)al[i]=au[i]=0n;
   else{put(al,i,al[i-1]+AL[i-H-1]/BigInt(i-H));put(au,i,au[i-1]+ceil(Aup[i-H],BigInt(i-H-1)))}
   assert(AL[i]<=Aup[i]&&al[i]<=au[i],"profile order")
 }
 const top=(n,d)=>{let i=Number(ceil(n*HH,d));assert(i>=0&&i<=6*H,"s upper");return Aup[i]};
 const bottom=(n,d)=>{if(n<=2n*d)return 0n;let i=Number(n*HH/d);assert(i>=0&&i<=6*H,"s lower");return al[i]};
 function integrate(a,b,upper,fn){let d=1500n*N,step=b-a,sum=0n;assert(step>0n,"interval");for(let j=0n;j<N;j++){let l=a*N+j*step,r=l+step;let v=fn(l,r,d);assert(v>=0n,"nonnegative envelope");sum+=v}return upper?ceil(sum*step,d):sum*step/d}
 const a=125n,b=174n,c=150n,e=423n,f=492n,h=500n;
 assert(a<c&&c<b&&b<375n&&375n<e&&e<f&&3n*f<1500n&&3n*f+a>1500n&&2n*f+e+b>1500n,"parameters");
 const M0=8n*al[6*H],M1=integrate(a,b,true,(l,r,d)=>ceil(8n*top(d-2n*l,2n*l)*r*d*d,(d-2n*r)*l*l));
 const one=s=>integrate(a,s,true,(l,r,d)=>ceil(48n*top(6n*d-12n*l,d)*d*d,(6n*d-12n*r)*l));
 const M2=one(f),M3=one(e);
 const low4=(l,r,d,branch)=>{let g=branch===0?logI(12n*l-d,d)[0]:logI(b*N,r-b*N)[0];return 48n*bottom(6n*d-12n*r,d)*g*d*d/(Q*(6n*d-12n*l)*r)};
 const M4=integrate(2n*a,a+b,false,(l,r,d)=>low4(l,r,d,0))+integrate(a+b,2n*b,false,(l,r,d)=>low4(l,r,d,1));
 const low5=(l,r,d,branch)=>{let aa=a*N,bb=b*N;let g=branch===0?logI((l-bb)*(l-aa),bb*aa)[0]:logI(bb*(r-aa),aa*(r-bb))[0];return 48n*bottom(6n*d-12n*r,d)*g*d*d/(Q*(6n*d-12n*l)*r)};
 const M5=integrate(a+b,2n*b,false,(l,r,d)=>low5(l,r,d,0))+integrate(2n*b,h,false,(l,r,d)=>low5(l,r,d,1));
 const tri=s=>integrate(s,500n,true,(l,r,d)=>ceil(8n*logI(d-2n*l,l)[1]*d*d,l*(d-r)));
 const mix=(a,b,s,strong)=>integrate(a,b,true,(l,r,d)=>{let log=logI(d-l-s*N,s*N)[1];return strong?ceil(36n*log*d**3n,5n*l*(d-r)**2n):ceil(8n*log*d*d,l*(d-r))});
 const M7=tri(f),M8=tri(e),M9=mix(a,c,f,true)+mix(c,f,f,false),M10=mix(b,e,e,false);
 function Lbounds(t,d){if(t*10n<=d){let [lo,hi]=logI(11n*t,d-t);return [36n*lo/5n,ceil(36n*hi,5n)]}let [lo,hi]=logI(11n,9n),[l2,h2]=logI(10n*t,d);return [36n*lo/5n+8n*l2,ceil(36n*hi,5n)+8n*h2]}
 const m13=(l,r,d)=>{let L=Lbounds(r,d)[1],g=logI(b*N,l)[1];return ceil(L*g*g*d*d,2n*Q*Q*l*l)};
 const M13=ceil(561522n*(integrate(a,c,true,m13)+integrate(c,b,true,m13)),1000000n);
 function Hup(t,d){let [lo,hi]=Lbounds(t,d);if(t*10n<=d)return ceil(36n*Q*(12n*t-d),5n*t)+hi-lo*d/t;let L0=Lbounds(d/10n,d)[1];return L0+ceil(72n*Q,5n)+80n*Q-(lo+8n*Q)*d/t}
 const m14=(l,r,d)=>ceil(Hup(r,d)*logI(h*N-l,b*N)[1]*d,Q*l);
 const M14=ceil(561522n*(integrate(a,c,true,m14)+integrate(c,b,true,m14)),1000000n);
 const vals=[M0,M1,M2,M3,M4,M5,M7,M8,M9,M10,M13,M14],n=4n*M0-M1-M2-M3+M4+M5-2n*M7-2n*M8-M9-M10-M13-M14;
 assert(1000n*n>836n*4n*Q,"0.836 not certified");
 return {scale:String(Q),profileGrid:H,intervalGrid:String(N),values:vals.map(String),numerator:String(n),den:String(4n*Q),cells:String(16n*N)};
}
console.log(JSON.stringify(strongCertificate(),null,2));
