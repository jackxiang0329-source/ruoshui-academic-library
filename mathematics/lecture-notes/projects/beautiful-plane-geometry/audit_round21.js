// 第二十一轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),proj=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/sq(sub(b,a)))),area=(a,b,c)=>Math.abs(cross(sub(b,a),sub(c,a)))/2;
let counts={symmedian:0,reflection:0,focus:0,directrix:0,orthocenter:0,ray:0,tangentarea:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
for(let j=1;j<=600;j++){
const A=[-.4+Math.sin(j),1.4+(j%11)*.1],B=[-2,0],C=[3,0],M=mid(B,C),r=dist(A,B)/dist(A,C),D=mul(add(B,mul(C,r*r)),1/(1+r*r)),I=mul(add(B,mul(C,r)),1/(1+r)),u=mul(sub(I,A),1/dist(I,A)),v=sub(M,A),reflect=sub(mul(u,2*dot(v,u)),v);
near(cross(mul(reflect,1/Math.hypot(...reflect)),mul(sub(D,A),1/dist(D,A))),0,"symmedian");
let verts=[.2,2.3,4.6].map(t=>[Math.cos(t),Math.sin(t)]),P=[Math.cos(j*.043),Math.sin(j*.043)],H=verts.reduce(add,[0,0]),ref=verts.map((_,i)=>sub(mul(proj(P,verts[(i+1)%3],verts[(i+2)%3]),2),P));near(cross(sub(ref[1],ref[0]),sub(ref[2],ref[0])),0,"reflection");near(cross(sub(ref[1],ref[0]),sub(H,ref[0])),0,"reflection");
let a=.6+(j%17)*.05,t=-1.8+(j%61)*.061,F=[a,0],T=[a*t*t,2*a*t],D0=[-a,2*a*t],N=mid(F,D0),normal=[1,-t];near(dist(T,F),dist(T,D0),"focus");near(dot(normal,N)+a*t*t,0,"focus");let ray=mul(sub(T,F),1/dist(T,F)),unit=mul(normal,1/Math.hypot(...normal)),out=sub(ray,mul(unit,2*dot(ray,unit)));near(dist(out,[1,0]),0,"ray");
let x=.4+(j%19)*.09,y=-1/x,X=[a*x*y,a*(x+y)];near(X[0],-a,"directrix");near(dot([1,-x],[1,-y]),0,"directrix");
let p=-1.8+(j%9)*.05,q=.1+(j%13)*.04,w=1.15+(j%23)*.04,AA=[a*p*q,a*(p+q)],BB=[a*q*w,a*(q+w)],CC=[a*w*p,a*(w+p)],HH=[-a,a*(p+q+w+p*q*w)];near(dot(sub(HH,AA),sub(BB,CC)),0,"orthocenter");near(dot(sub(HH,BB),sub(AA,CC)),0,"orthocenter");near(dot(sub(HH,CC),sub(AA,BB)),0,"orthocenter");
let m=Math.sin(j),h=.4+(j%31)*.05,L=[m-h,(m-h)**2],R=[m+h,(m+h)**2],V=[m,m*m],X0=[m,m*m-h*h];near(dist(mid(mid(L,R),X0),V),0,"tangentarea");near(area(L,R,X0),2*area(L,R,V),"tangentarea");
}return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}}
console.log(JSON.stringify(regression()));
