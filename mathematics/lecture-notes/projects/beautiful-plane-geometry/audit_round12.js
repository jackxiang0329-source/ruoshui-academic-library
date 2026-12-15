// 第十二轮数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],norm=a=>Math.hypot(...a),sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],mid=(a,b)=>mul(add(a,b),.5),dist=(a,b)=>norm(sub(a,b)),ds=(a,b)=>sq(sub(a,b)),area=(a,b,c)=>Math.abs(cross(sub(b,a),sub(c,a)))/2,pt=(r,t)=>[r*Math.cos(t),r*Math.sin(t)];
let counts={inversion:0,eulerquad:0,orthodiag:0,mediansquares:0,mediantriangle:0,vanaubelcevian:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+": "+e);maxerr=Math.max(maxerr,e);counts[k]++}
function intersect(a,b,c,d){let u=sub(b,a),v=sub(d,c);return add(a,mul(u,cross(sub(c,a),v)/cross(u,v)))}
for(let j=1;j<=650;j++){
 let a=.4+(j%31)*.08,b=.6+(j%29)*.09,t=j*.117,p=pt(a,t),q=pt(b,t+(j%4===0?0:j%4===1?Math.PI:.71)),k=2.1,pp=mul(p,k*k/sq(p)),qq=mul(q,k*k/sq(q));near(dist(pp,qq),k*k*dist(p,q)/(a*b),"inversion");
 let A=[-2,.2],B=[-.7,2+.5*Math.sin(j)],C=[2.5,1],D=[.5,-1.4+.3*Math.cos(j)],M=mid(A,C),N=mid(B,D);near(ds(A,B)+ds(B,C)+ds(C,D)+ds(D,A),ds(A,C)+ds(B,D)+4*ds(M,N),"eulerquad");
 let x=.4+(j%17)*.08,y=.5+(j%19)*.1,z=.6+(j%23)*.07,w=.7+(j%13)*.09,theta=.25+(j%40)*.063;
 let U=[x,0],V=pt(y,theta),W=[-z,0],T=pt(w,theta+Math.PI);near(ds(U,V)+ds(W,T)-ds(V,W)-ds(T,U),-2*(x+z)*(y+w)*Math.cos(theta),"orthodiag");
 let E=[-2.2,0],F=[2.1,0],J=[.8*Math.sin(j),.6+(j%27)*.1],G=mul(add(add(E,F),J),1/3);
 let ma=dist(J,mid(E,F)),mb=dist(E,mid(F,J)),mc=dist(F,mid(J,E));near(ma*ma+mb*mb+mc*mc,.75*(ds(E,F)+ds(F,J)+ds(J,E)),"mediansquares");
 let X=sub(add(J,E),G);near(dist(G,X),dist(G,F),"mediantriangle");near(2.25*area(G,J,X),.75*area(J,E,F),"mediantriangle");
 let l=1+(j%7),m=2+(j%11),n=3+(j%13),P=mul(add(add(mul(J,l),mul(E,m)),mul(F,n)),1/(l+m+n));
 let L=intersect(J,P,E,F),R=intersect(E,P,F,J),S=intersect(F,P,J,E);
 near(dist(J,P)/dist(P,L),dist(J,R)/dist(R,F)+dist(J,S)/dist(S,E),"vanaubelcevian");
}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr};
}
console.log(JSON.stringify(regression()));
