// 第二十二轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),proj=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/sq(sub(b,a)))),circ=(a,b,c)=>{let u=sub(b,a),v=sub(c,a),f=2*cross(u,v);return add(a,[(sq(u)*v[1]-sq(v)*u[1])/f,(u[0]*sq(v)-v[0]*sq(u))/f])},bary=(tr,w)=>mul(tr.map((v,i)=>mul(v,w[i])).reduce(add,[0,0]),1/w.reduce((a,b)=>a+b,0));
let counts={isogonal:0,inellipse:0,steinermax:0,brocard:0,brocardcircle:0,hyperbola:0,legacy:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
for(let j=1;j<=600;j++){
let tr=[[.8*Math.sin(j)-.6,1.4+(j%17)*.09],[-2,0],[2.7,0]],x=sq(sub(tr[1],tr[2])),y=sq(sub(tr[2],tr[0])),z=sq(sub(tr[0],tr[1])),w=[1+j%7,2+j%11,3+j%13],P=bary(tr,w),Q=bary(tr,[x/w[0],y/w[1],z/w[2]]),M=mid(P,Q),feet=tr.flatMap((_,i)=>[P,Q].map(p=>proj(p,tr[(i+1)%3],tr[(i+2)%3]))),rho=dist(M,feet[0]);
for(let i=0;i<3;i++){near(dist(M,feet[2*i]),rho,"isogonal");near(dist(M,feet[2*i+1]),rho,"isogonal");near(dist(P,sub(mul(feet[2*i+1],2),Q)),2*rho,"inellipse")}
let lam=.2+(j%17)*.06,mu=.2+(j%11)*.05;if(lam+mu>2)mu=2-lam;let deficit=1-lam*mu-(lam-mu)**2/4;if(deficit< -1e-10)throw Error("deficit");near(deficit,1-(lam+mu)**2/4,"steinermax");
let Bp=bary(tr,[x*z,x*y,y*z]),Bq=bary(tr,[x*y,y*z,z*x]),K=bary(tr,[x,y,z]),O=circ(...tr),R=dist(O,tr[0]),delta=Math.abs(cross(sub(tr[1],tr[0]),sub(tr[2],tr[0])))/2,omega=Math.atan2(4*delta,x+y+z),ang=(a,b)=>Math.atan2(Math.abs(cross(a,b)),dot(a,b));
for(let i=0;i<3;i++){near(ang(sub(tr[(i+1)%3],tr[i]),sub(Bp,tr[i])),omega,"brocard");near(ang(sub(tr[(i+2)%3],tr[i]),sub(Bq,tr[i])),omega,"brocard")}
for(const v of [Bp,Bq]){near(dot(sub(v,O),sub(v,K)),0,"brocardcircle");near(sq(sub(v,O)),R*R*(1-4*Math.sin(omega)**2),"brocardcircle")}
let a=1.1+(j%19)*.09,b=.6+(j%11)*.07,t=-1.5+j%59*.052,f=Math.hypot(a,b),F=[f,0],G=[-f,0],n=[Math.cosh(t)/a,-Math.sinh(t)/b],pr=v=>add(v,mul(n,(1-dot(n,v))/sq(n))),H=pr(F),L=pr(G),Lp=mul(L,-1);near(dist(H,F)*dist(L,G),b*b,"hyperbola");near(cross(sub(H,F),sub(Lp,F)),0,"hyperbola");near(dist(H,[0,0]),a,"hyperbola");near(dist(Lp,[0,0]),a,"hyperbola");
}
const A=[-1,2],B=[-2,0],C=[3,0],D=[-1,0],I=[-1/3,0];near(dist(B,D)/dist(D,C),sq(sub(A,B))/sq(sub(A,C)),"legacy");near(dist(B,I)/dist(I,C),dist(A,B)/dist(A,C),"legacy");
let P=[1.2,-1.6],tr=[[0,2],[-2,0],[2,0]],H=[0,2],ref=tr.map((_,i)=>sub(mul(proj(P,tr[(i+1)%3],tr[(i+2)%3]),2),P));near(cross(sub(ref[1],ref[0]),sub(ref[2],ref[0])),0,"legacy");near(cross(sub(ref[1],ref[0]),sub(H,ref[0])),0,"legacy");
const U=[.448,-1.12],V=[1.09375,1.75],X=[-.7,.315];near(dot(sub(U,X),sub(V,X)),0,"legacy");near(U[1]**2,2.8*U[0],"legacy");near(V[1]**2,2.8*V[0],"legacy");
const t=[[-.175,-.525],[.2625,1.225],[-1.05,.35]],h=[-.7,.2625];for(let i=0;i<3;i++)near(dot(sub(h,t[i]),sub(t[(i+1)%3],t[(i+2)%3])),0,"legacy");
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}}
console.log(JSON.stringify(regression()));
