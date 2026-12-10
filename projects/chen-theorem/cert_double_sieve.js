// 第十二批：十五项组合的保守半水平数值证书。
// 运行：node cert_double_sieve.js；不依赖任何第三方包。
'use strict';
function certificate(){
  // 所有证书运算均为 BigInt。Number 仅用于有界数组下标。
  const J=10n**14n,H=16384,HH=BigInt(H),N1=4096n,N2=1024n;
  const ceil=(a,b)=>{if(a<0n||b<=0n)throw Error("非负除法范围");return (a+b-1n)/b};
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const A=[1n,12n],B=[29n,250n],E=[141n,500n],F=[41n,125n];
  // 精确检查指数条件；公分母1500。
  const a=125n,b=174n,c=375n,e=423n,f=492n,D0=1500n,h0=500n;
  assert(a<b&&b<c&&c<e&&e<f&&3n*f<D0,"参数次序");
  assert(3n*a+c===D0/2n&&3n*f+a>D0&&2n*f+e+b>D0,"转换参数");
  assert(2n*b<h0&&2n*(D0-4n*b)>7n*b&&2n*(D0-2n*b-h0)>7n*b,"Buchstab变量范围");
  let AL=[],AU=[],al=[],au=[];
  for(let i=0;i<=6*H;i++){
    if(i<=3*H){AL[i]=AU[i]=J}
    else{
      AL[i]=AL[i-1]+al[i-H-1]/BigInt(i-H);
      AU[i]=AU[i-1]+ceil(au[i-H],BigInt(i-H-1));
    }
    if(i<=2*H){al[i]=au[i]=0n}
    else{
      al[i]=al[i-1]+AL[i-H-1]/BigInt(i-H);
      au[i]=au[i-1]+ceil(AU[i-H],BigInt(i-H-1));
    }
    assert(AL[i]<=AU[i]&&al[i]<=au[i],"延迟微分上下界");
  }
  function Aup(n,d){const i=Number(ceil(n*HH,d));assert(i>=0&&i<=6*H,"筛参数上端");return AU[i]}
  function alo(n,d){if(n<=2n*d)return 0n;const i=Number(n*HH/d);assert(i>=0&&i<=6*H,"筛参数下端");return al[i]}
  // 对区间各格的上界求和，再对积分面积向上取整。
  function upper(l,r,fn){
    const [a,b]=l,[c,d]=r,D=b*d*N1,h=c*b-a*d;
    assert(h>=0n,"积分区间");let sum=0n;
    for(let j=0n;j<N1;j++){const L=a*d*N1+j*h,R=L+h;sum+=fn(L,R,D)}
    return ceil(sum*h,D)
  }
  function logI(p,q){
    assert(p>=q&&q>0n,"对数有理参数");
    const v=p-q,w=p+q;let lo=0n,hi=0n;
    for(let k=1n;k<=39n;k+=2n){
      const num=2n*J*v**k,den=k*w**k;
      lo+=num/den;hi+=ceil(num,den)
    }
    hi+=ceil(2n*J*v**41n*w*w,41n*w**41n*(w*w-v*v));
    return [lo,hi]
  }
  const M0=8n*al[6*H];
  const M1=upper(A,B,(l,r,D)=>ceil(8n*Aup(D-2n*l,2n*l)*r*D*D,(D-2n*r)*l*l));
  const one=s=>upper(A,s,(l,r,D)=>ceil(48n*Aup(6n*D-12n*l,D)*D*D,(6n*D-12n*r)*l));
  const M2=one(F),M3=one(E);
  const D=1500n*N2,DN=D*N2;let sum4=0n,sum5=0n;
  for(let i=0n;i<N2;i++){
    const l=125n*N2+49n*i,r=l+49n,b=174n*N2,h=500n*N2,jac4=b-r,jac5=h-r-b;
    for(let j=0n;j<N2;j++){
      let uL=l*N2+(b-l)*j,uR=r*N2+(b-r)*(j+1n);
      let sl=6n*DN-12n*(r*N2+uR),sh=6n*DN-12n*(l*N2+uL);
      sum4+=48n*alo(sl,DN)*jac4*DN*DN/(r*uR*sh);
      uL=b*N2+(h-r-b)*j;uR=b*N2+(h-l-b)*(j+1n);
      sl=6n*DN-12n*(r*N2+uR);sh=6n*DN-12n*(l*N2+uL);
      sum5+=48n*alo(sl,DN)*jac5*DN*DN/(r*uR*sh)
    }
  }
  const M4=sum4*49n/DN,M5=sum5*49n/DN;
  const tri=s=>{const [c,d]=s;return 8n*upper([2n,1n],[d-c,c],(l,r,D)=>ceil(logI(r-D,D)[1]*D,l))};
  const mix=(a,s)=>{const [c,d]=s;return 8n*upper(a,s,(l,r,D)=>ceil(logI((D-l)*d-c*D,c*D)[1]*D*D,l*(D-l)))};
  const M7=tri(F),M8=tri(E),M9=mix(A,F),M10=mix(B,E);
  const r13=upper(A,B,(l,r,D)=>{
    const a=logI(12n*r,D)[1],b=logI(29n*D,250n*l)[1];
    return ceil(a*b*b*D*D,2n*J*J*l*l)
  });
  const r14=upper(A,B,(l,r,D)=>{
    const a=logI(12n*r,D)[0],b=logI((D-3n*l)*250n,87n*D)[1];
    const inner=12n*J-(J+a)*D/r;
    return ceil(inner*b*D,J*l)
  });
  const M13=ceil(8n*561522n*r13,1000000n),M14=ceil(8n*561522n*r14,1000000n);
  const values=[M0,M1,M2,M3,M4,M5,M7,M8,M9,M10,M13,M14];
  const expected=[1347333891240080n,389260319383114n,2043926295379162n,1733247390463598n,69628195036902n,211328429675248n,461001566280n,43448362919296n,517240282787688n,546922689239224n,2362430991251n,18494620342302n];
  assert(values.every((v,i)=>v===expected[i]),"积分端点复算不一致");
  const n=4n*M0-M1-M2-M3+M4+M5-2n*M7-2n*M8-M9-M10-M13-M14,den=4n*J;
  assert(n===331019432114979n&&1000n*n>827n*den,"最终下界");
  return {scale:String(J),indices:[0,1,2,3,4,5,7,8,9,10,13,14],directions:["下","上","上","上","下","下","上","上","上","上","上","上"],bounds:values.map(String),numerator:String(n),denominator:String(den),gridPoints:6*H+1,oneDimensionalCells:9*Number(N1),twoDimensionalCells:2*Number(N2*N2)};
}
console.log(JSON.stringify(certificate(), null, 2));
