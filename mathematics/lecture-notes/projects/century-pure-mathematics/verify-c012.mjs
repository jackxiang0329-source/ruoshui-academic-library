// C012：张益唐原刊最终数值条件的精确整数复算。
export function verify(){
const k=3500000n,l=180n,t=1000000n;
const a=2n*(2n*l+1n)*k*(t-1n), b=(l+1n)*(k+2n*l+1n)*t;
const c=4n*292n*(t+1n), d=293n*t;
const numerator=a*d-c*b, denominator=b*d;
if(numerator*1000n<=denominator)throw Error("主项余量不足");
if(k*(k+2n*l+1n)*293n>=100000000n*(2n*l+1n)*(2n*l+2n)*292n)throw Error("kappa比例");
const N=70000000, M=3500000, composite=new Uint8Array(N/2);
composite[0]=1;
for(let p=3;p*p<N;p+=2)if(!composite[(p-1)/2])for(let j=p*p;j<N;j+=2*p)composite[(j-1)/2]=1;
let piN=1,piM=1;
for(let j=1;j<composite.length;j++)if(!composite[j]){piN++;if(2*j+1<=M)piM++;}
if(piN-piM<=M)throw Error("素数计数不足");
return {piN,piM,difference:piN-piM,marginNumerator:numerator.toString(),marginDenominator:denominator.toString(),marginGreaterThan:"1/1000"};
}
console.log(JSON.stringify(verify(),null,2));
