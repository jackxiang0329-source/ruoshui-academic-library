// 第十六轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],sq=a=>dot(a,a),dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),proj=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/sq(sub(b,a)))),circ=(a,b,c)=>{let u=sub(b,a),v=sub(c,a),f=2*cross(u,v);return add(a,[(sq(u)*v[1]-sq(v)*u[1])/f,(u[0]*sq(v)-v[0]*sq(u))/f])};
let counts={orthopole:0,delongchamps:0,miquel:0,newton:0,orthocenters:0,coaxial:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
for(let j=1;j<=500;j++){
let A=[.4*Math.sin(j),1.5+.4*Math.cos(j)],B=[-1.6,.2],C=[1.8,-.1],a=dist(B,C),b=dist(C,A),c=dist(A,B),L0=[-.5,.4],L1=add(L0,[Math.cos(j*.09),Math.sin(j*.09)]),Ap=proj(A,L0,L1),Bp=proj(B,L0,L1),Cp=proj(C,L0,L1),D=proj(Ap,B,C),E=proj(Bp,C,A),F=proj(Cp,A,B);
near(sq(sub(B,D))-sq(sub(C,D))+sq(sub(C,E))-sq(sub(A,E))+sq(sub(A,F))-sq(sub(B,F)),0,"orthopole");
let O=circ(A,B,C),H=sub(add(add(A,B),C),mul(O,2)),L=sub(mul(O,2),H),powers=[sq(sub(L,A))-a*a,sq(sub(L,B))-b*b,sq(sub(L,C))-c*c];near(powers[0],powers[1],"delongchamps");near(powers[1],powers[2],"delongchamps");
let u=2.5+.2*Math.sin(j),v=2+.17*Math.cos(j),w=-1.5+.2*Math.cos(j),z=1+.12*Math.sin(2*j),x=(z-v)/(-v/u+z/w),y=v-v*x/u;
let P=[[0,0],[u,0],[w,0],[0,v],[0,z],[x,y]],g=[[0,1,3],[0,2,4],[1,2,5],[3,4,5]],o=g.map(ix=>circ(...ix.map(i=>P[i]))),rs=g.map((ix,i)=>dist(o[i],P[ix[0]])),dc=sub(o[1],o[0]),t=[-dc[1],dc[0]],M=mul(t,2*dot(o[0],t)/sq(t));
for(let i=0;i<4;i++)near(dist(M,o[i]),rs[i],"miquel");
let N=[mid(P[0],P[5]),mid(P[1],P[4]),mid(P[2],P[3])];near(cross(sub(N[1],N[0]),sub(N[2],N[0])),0,"newton");
let Q=[[0,1],[0,3],[1,3],[2,4]].map(ix=>sub(mul(proj(M,P[ix[0]],P[ix[1]]),2),M)),dir=sub(Q[1],Q[0]);
for(let i=0;i<4;i++){let H=sub(g[i].map(k=>P[k]).reduce(add,[0,0]),mul(o[i],2));near(cross(sub(H,Q[0]),dir),0,"orthocenters");near(cross(sub(Q[i],Q[0]),dir),0,"orthocenters")}
let h=.5+(j%30)*.07,T=h+.3+(j%19)*.08,k2=(T+h)/(T-h),r=Math.sqrt(T*T-h*h),X=[T+r*Math.cos(j),r*Math.sin(j)];near(sq(sub(X,[-h,0])),k2*sq(sub(X,[h,0])),"coaxial");
}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}
}
console.log(JSON.stringify(regression()));
