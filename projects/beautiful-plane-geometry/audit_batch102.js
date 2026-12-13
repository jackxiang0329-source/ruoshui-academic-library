function audit(){
 let checks=0,gerretsen=0,tangentNormals=0,asymptoteNormals=0,noTangentNormals=0,falseBranch=0,twoOnOneBranch=0,oneOnEachBranch=0,parallelAsymptote=0,tangentIntegerExamples=0,reflectionPairs=0;
 const ok=v=>{if(!v)throw Error("audit assertion "+checks);checks++;};
 for(let x=1n;x<=24n;x++)for(let y=1n;y<=24n;y++)for(let z=1n;z<=24n;z++){
  gerretsen++;const P=x+y+z,Q=x*y+y*z+z*x,T=x*y*z,D=(x-y)**2n*(y-z)**2n*(z-x)**2n;
  const N=P*P*Q*Q+2n*P*Q*T+9n*T*T-4n*P*P*P*T,[U,V,W]=[x*y,y*z,z*x].sort((a,b)=>a>b?-1:a<b?1:0);
  const S=Q*Q*Q-4n*P*Q*T+9n*T*T,SOS=(U-V)**2n*(U+V-W)+W*(U-W)*(V-W);
  ok(S===SOS);ok(N===D+4n*S);ok(N>=0n);ok((N===0n)===(x===y&&y===z));
 }
 for(let a=1n;a<=12n;a++)for(let b=1n;b<=12n;b++)for(let u=-12n;u<=12n;u++)for(let v=-12n;v<=12n;v++){
  if(u===0n&&v===0n)continue;
  const N=u*u+v*v,c2=a*a+b*b,K=a*a*u*u-b*b*v*v,tangentH2=c2*u*u-b*b*N,falseH2=c2*u*u+b*b*N;
  ok(tangentH2===K);ok(falseH2-K===2n*b*b*N);ok(falseH2>c2*u*u);
  if(K>0n){tangentNormals++;let w=BigInt(Math.floor(Math.sqrt(Number(K))));while((w+1n)*(w+1n)<=K)w++;while(w*w>K)w--;if(w*w===K&&w>0n)for(const sw of [w,-w]){const X=a*a*u,Y=-b*b*v;ok(X*X*b*b-Y*Y*a*a===sw*sw*a*a*b*b);ok(u*X+v*Y===K);ok(K/sw===sw);tangentIntegerExamples++;}}
  else if(K===0n){asymptoteNormals++;ok((a*u)*(a*u)===(b*v)*(b*v));}else noTangentNormals++;
  falseBranch++;if(K>0n)twoOnOneBranch++;else if(K<0n)oneOnEachBranch++;else parallelAsymptote++;
 }
 const buckets=new Map();for(let x=-10n;x<=10n;x++)for(let y=-10n;y<=10n;y++){const n=x*x+y*y;if(!n)continue;const k=n.toString();if(!buckets.has(k))buckets.set(k,[]);buckets.get(k).push([x,y,n]);}
 for(const list of buckets.values())for(let i=0;i<list.length;i++)for(let j=i+1;j<list.length;j++){const [x,y,n]=list[i],[u,v]=list[j],dot=x*u+y*v;ok(2n*(n-dot)===(x-u)*(x-u)+(y-v)*(y-v));ok(n-dot>0n);reflectionPairs++;}
 return {checks,gerretsen_integer_triples:gerretsen,tangent_normal_parameters:tangentNormals,asymptote_normal_parameters:asymptoteNormals,no_tangent_parameters:noTangentNormals,hyperbola_false_branch_parameters:falseBranch,false_branch_two_points_one_branch:twoOnOneBranch,false_branch_one_point_each_branch:oneOnEachBranch,false_branch_parallel_asymptote_one_point:parallelAsymptote,exact_integer_tangent_examples:tangentIntegerExamples,reflection_unit_vector_pairs:reflectionPairs};
}
console.log(JSON.stringify(audit()));
