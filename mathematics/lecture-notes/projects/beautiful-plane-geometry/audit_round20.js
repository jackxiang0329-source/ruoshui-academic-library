// 第二十轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),proj=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/sq(sub(b,a)))),area=(a,b,c)=>Math.abs(cross(sub(b,a),sub(c,a)))/2;
let counts={weitz:0,median:0,orthic:0,anglecircle:0,ponceletcircle:0,ponceletellipse:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
function step(P,I,Q){ // Q is symmetric positive definite ellipse shape matrix, outer unit circle
 const v=sub(P,I),a=Q[0],b=Q[1],c=Q[2]; // transform external point to unit-circle coordinates using Cholesky
 const l=Math.sqrt(a),m=b/l,n=Math.sqrt(c-m*m),u=[v[0]/l,(v[1]-m*v[0]/l)/n],z=sq(u),w=Math.sqrt(z-1);
 for(const sign of [-1,1]){const t=mul(add(u,mul([-u[1],u[0]],sign*w)),1/z),T=add(I,[l*t[0],m*t[0]+n*t[1]]),dir=sub(T,P),N=sub(P,mul(dir,2*dot(P,dir)/sq(dir)));if(cross(sub(N,P),sub(I,P))>0)return N}
 throw Error("no directed tangent");
}
for(let j=1;j<=600;j++){
let A=[0,0],B=[2.4,.0],C=[1.1+2*Math.sin(j),.6+(j%23)*.13],E=[1.2,1.2*Math.sqrt(3)],S=area(A,B,C);
near(sq(sub(B,C))+sq(sub(A,C))+sq(sub(A,B))-4*Math.sqrt(3)*S,2*sq(sub(C,E)),"weitz");near(sq(sub(C,A))+sq(sub(C,B)),2*sq(sub(C,mid(A,B)))+sq(sub(A,B))/2,"median");
let a0=.45+.2*Math.sin(j),b0=2.1+.15*Math.cos(j),c0=4.3+.15*Math.sin(2*j),tr=[a0,b0,c0].map(t=>[Math.cos(t),Math.sin(t)]),[U,V,W]=tr; // all cyclic gaps less than pi => acute
let feet=tr.map((p,i)=>proj(p,tr[(i+1)%3],tr[(i+2)%3])),L=feet.reduce((v,p,i)=>v+dist(p,feet[(i+1)%3]),0),S0=area(...tr),Sh=area(...feet),cos=tr.map((p,i)=>dot(sub(tr[(i+1)%3],p),sub(tr[(i+2)%3],p))/(dist(p,tr[(i+1)%3])*dist(p,tr[(i+2)%3])));
near(L,2*S0,"orthic");near(2*Sh/L,2*cos.reduce((a,b)=>a*b,1),"orthic");
let R=2.4+(j%13)*.12,I=[.7*Math.cos(j),.8*Math.sin(j)],alpha=.2+(j%20)*.05,sa=Math.sin(alpha),ca=Math.cos(alpha),bb=R*sa-I[0],cc=sq(I)-R*R,t=-cc/(bb+Math.sqrt(bb*bb-cc*ca*ca)),rho=t*sa;if(!(t>0&&rho<R))throw Error("positive root");near(dist([t,0],I),R-rho,"anglecircle");
let P=[Math.cos(j*.033),Math.sin(j*.033)],X=P;for(let i=0;i<3;i++)X=step(X,[-.4,-.2],[.16,0,.16]);near(dist(X,P),0,"ponceletcircle");
let ae=.55+(j%33)*.01,be=Math.sqrt(1-ae*ae);X=P;for(let i=0;i<4;i++)X=step(X,[0,0],[ae*ae,0,be*be]);near(dist(X,P),0,"ponceletellipse");
}return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}}
console.log(JSON.stringify(regression()));
