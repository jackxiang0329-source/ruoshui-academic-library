'use strict';
// Buchstab函数：整数上界，余下半轴由连续延迟方程归纳。
function buchstabCertificate(){
 const H=1048576,J=10n**14n,h=BigInt(H),ceil=(a,b)=>(a+b-1n)/b;
 const hi=new BigInt64Array(9*H/2+1);let max=0n,at=0;
 for(let i=H;i<=9*H/2;i++){
   const next=i<=2*H?J:hi[i-1]+ceil(hi[i-H],BigInt(i-H-1));
   if(next<0n||next>=(1n<<63n))throw Error('定宽存储溢出');
   hi[i]=next;
   if(i>7*H/2){const bound=ceil(hi[i]*h,BigInt(i-1));if(bound>max){max=bound;at=i}}
 }
 const threshold=561522n*10n**8n;
 if(max!==56152196161473n||at!==4422410)throw Error('证书复算不一致');
 if(max>threshold)throw Error("上界不够精细："+max);
 return {H,scale:String(J),max:String(max),at,threshold:String(threshold),cells:H,recurrences:5*H/2};
}
console.log(JSON.stringify(buchstabCertificate(),null,2));
