// 第79轮：临界圆周子集分类、正六边形中心及菱形等号构型的精确回归。
function audit(){
 let n=0,subsets=0,triads=0,arcSets=0,centers=0,rhombi=0;
 const ck=x=>{if(!x)throw Error("断言失败 "+(n+1));n++};
 // 圆周等分网格：用整数角指标判断弦长，不调用浮点三角函数。
 for(const N of [6,9,12,15,18]){
  const k=N/3;
  for(let mask=1;mask<(1<<N);mask++){
   const E=[];for(let i=0;i<N;i++)if(mask&(1<<i))E.push(i);
   let ok=true;for(let i=0;i<E.length&&ok;i++)for(let j=i+1;j<E.length;j++){const d=E[j]-E[i];if(Math.min(d,N-d)>k){ok=false;break}}
   let arc=false;for(const a of E){if(E.every(b=>(b-a+N)%N<=k)){arc=true;break}}
   const triple=E.length===3&&E[1]-E[0]===k&&E[2]-E[1]===k;
   ck(ok===(arc||triple));ck(!(arc&&triple));subsets++;
   if(triple)triads++;if(arc)arcSets++;
  }
 }
 // 正六边形的三投影中点相容式；实际坐标为 (x,sqrt(3)*y)。
 // m_i 为实际投影中点的四倍，c=(m0/4,sqrt(3)*(m1-m2)/12)。
 for(let a=-12n;a<=12n;a++)for(let b=-12n;b<=12n;b++){
  const c=-a-b,X=3n*a,Y=b-c; // 中心坐标为 (X/12,sqrt(3)*Y/12)
  ck(2n*X===6n*a);ck(-X+3n*Y===6n*b);ck(-X-3n*Y===6n*c);
  for(let i=-2n;i<=2n;i++)for(let j=-2n;j<=2n;j++){
   const U=X+i,V=Y+j;
   const offsets=[2n*(U-X),-(U-X)+3n*(V-Y),-(U-X)-3n*(V-Y)];
   ck(offsets[0]+offsets[1]+offsets[2]===0n);
  }
  centers++;
 }
 // 菱形等号构型：对角线分别为2a、2b，以坐标平方检验直径及周长平方。
 for(let a=1n;a<=60n;a++)for(let b=1n;b<=a;b++){
  const P=[[a,0n],[0n,b],[-a,0n],[0n,-b]],dist=(p,q)=>(p[0]-q[0])**2n+(p[1]-q[1])**2n;
  let D2=0n;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(dist(P[i],P[j])>D2)D2=dist(P[i],P[j]);
  ck(D2===4n*a*a);
  const s=dist(P[0],P[1]);ck(P.every((p,i)=>dist(p,P[(i+1)%4])===s));
  ck(16n*s===4n*(D2+4n*b*b));rhombi++;
 }
 return {assertions:n,subsets,triads,arcSets,centers,rhombi};
}
console.log(audit());
