// Exact arithmetic in Z[w], w^2+w+1=0.
const assert=require('node:assert/strict');
const add=([a,b],[c,d])=>[a+c,b+d];
const neg=([a,b])=>[-a,-b];
const sub=(x,y)=>add(x,neg(y));
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d];
const conj=([a,b])=>[a-b,-b];
const scale=([a,b],n)=>[a*n,b*n];
const norm=([a,b])=>a*a-a*b+b*b;
const det=([a,b],[c,d])=>a*d-b*c;
const w=[[1,0],[0,1],[-1,-1]];
let checks=0,cases=0,eq=0;
function ok(x){assert.ok(x);checks++}
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++){
 const u=[a,b],v=[c,d],U=norm(u),V=norm(v);
 if(U<=V)continue;
 const z=w.map((r,j)=>add(mul(u,r),mul(v,w[(3-j)%3])));
 const I=w.map((r,j)=>sub(mul(u,r),scale(mul(v,w[(3-j)%3]),2)));
 const O=w.map((r,j)=>sub(mul(v,w[(3-j)%3]),scale(mul(u,r),2)));
 if(V===0)eq++;else cases++;
 const fi=neg(mul(mul(v,v),conj(u))),fo=neg(mul(mul(u,u),conj(v)));
 for(let j=0;j<3;j++){
  const k=(j+1)%3,l=(j+2)%3,base=sub(z[l],z[k]);
  ok(norm(sub(I[j],z[k]))===norm(base));
  ok(norm(sub(I[j],z[l]))===norm(base));
  ok(norm(sub(O[j],z[k]))===norm(base));
  ok(norm(sub(O[j],z[l]))===norm(base));
  ok(det(base,sub(I[j],z[k]))>0);
  ok(det(base,sub(O[j],z[k]))<0);
  ok(det(sub(O[j],z[j]),sub(fo,scale(z[j],U)))===0);
  ok(norm(sub(O[j],z[j]))===9*U);
  if(V>0){
   ok(det(sub(I[j],z[j]),sub(fi,scale(z[j],V)))===0);
   ok(norm(sub(I[j],z[j]))===9*V);
  }else ok(norm(sub(I[j],z[j]))===0);
 }
 ok(norm(fo)===U*U*V);
 if(V>0)ok(norm(fi)===V*V*U);
}
console.log(JSON.stringify({cases,equilateral: eq,checks}));
