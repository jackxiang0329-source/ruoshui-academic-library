// 第十八轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),J=a=>[-a[1],a[0]],sum=a=>a.reduce(add,[0,0]),proj=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/sq(sub(b,a))));
let counts={pompeiu:0,flag:0,bottema:0,thebault:0,pedalinverse:0,centroids:0,carnot:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
for(let j=1;j<=600;j++){
let ang=j*.057,abc=[0,1,2].map(i=>[Math.cos(i*2*Math.PI/3),Math.sin(i*2*Math.PI/3)]),X=[Math.cos(ang),Math.sin(ang)],dd=abc.map(a=>dist(a,X)).sort((a,b)=>a-b);near(dd[0]+dd[1],dd[2],"pompeiu");
let A=[0,0],B=[2,.2],C=[2.6,1.2+.3*Math.sin(j)],D=sub(C,B),P=[Math.cos(j),Math.sin(j)];near(sq(sub(P,A))+sq(sub(P,C))-sq(sub(P,B))-sq(sub(P,D)),(sq(sub(A,C))-sq(sub(B,D)))/2,"flag");
let U=add(A,J(sub(A,P))),V=sub(B,J(sub(B,P))),Z=add(A,J(sub(A,B)));near(dist(mid(U,V),mid(B,Z)),0,"bottema");
let q=[A,B,C,D],centers=q.map((v,i)=>sub(mid(v,q[(i+1)%4]),mul(J(sub(q[(i+1)%4],v)),.5))),edges=centers.map((v,i)=>sub(centers[(i+1)%4],v));near(sq(edges[0]),sq(edges[1]),"thebault");near(dot(edges[0],edges[1]),0,"thebault");
let tr=[.2,2.1,4.5].map(t=>[Math.cos(t),Math.sin(t)]),p=[.4*Math.cos(ang),.4*Math.sin(ang)],z=mul(p,1/sq(p)),f=tr.map((_,i)=>proj(p,tr[(i+1)%3],tr[(i+2)%3])),g=tr.map((_,i)=>proj(z,tr[(i+1)%3],tr[(i+2)%3]));for(let i=0;i<3;i++)near(dist(g[i],g[(i+1)%3]),dist(f[i],f[(i+1)%3])/Math.sqrt(sq(p)),"pedalinverse");
let quad=[.15,1.4+.05*Math.sin(j),3.3,4.9].map(t=>[Math.cos(t),Math.sin(t)]),W=sum(quad),K=mul(W,1/3);for(const a of quad)near(dist(mul(sub(W,a),1/3),K),1/3,"centroids");
let h=[.6*Math.cos(j),1.8*Math.sin(j)],df=tr.map((_,i)=>proj(h,tr[(i+1)%3],tr[(i+2)%3]));let val=0;for(let i=0;i<3;i++)val+=sq(sub(tr[(i+1)%3],df[i]))-sq(sub(tr[(i+2)%3],df[i]));near(val,0,"carnot");
}return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}}
console.log(JSON.stringify(regression()));
