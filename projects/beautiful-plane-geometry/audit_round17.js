// 第十七轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],sq=a=>a[0]**2+a[1]**2,dist=(a,b)=>Math.hypot(...sub(a,b)),inv=(a,k=1)=>mul(a,k*k/sq(a));let counts={invcircle:0,tangentinv:0,apollonius:0,orthinv:0,isodynamicinv:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
for(let j=1;j<=600;j++){
let t=j*.073,k=.8+(j%17)*.07,u=[j%2?2.5:.3,.2],r=1.1,p=sq(u)-r*r,x=add(u,[r*Math.cos(t),r*Math.sin(t)]),xp=inv(x,k),up=mul(u,k*k/p);near(dist(xp,up),k*k*r/Math.abs(p),"invcircle");
let through=[1+Math.cos(t),Math.sin(t)];if(sq(through)>1e-6)near(inv(through,k)[0],k*k/2,"invcircle");
let A=[2.5,.2],B=[-1.6,1.9],ra=.5+(j%7)*.09,rb=.6+(j%5)*.1,pa=sq(A)-ra*ra,pb=sq(B)-rb*rb,t2=sq(sub(A,B))-(ra-rb)**2,ta=sq(sub(mul(A,1/pa),mul(B,1/pb)))-(ra/pa-rb/pb)**2;near(ta/(ra*rb/(pa*pb)),t2/(ra*rb),"tangentinv");
let ratio=j%2?.4+(j%9)*.04:1.4+(j%11)*.07,center=(-1-ratio*ratio)/(1-ratio*ratio),rad=2*ratio/Math.abs(1-ratio*ratio),X=[center+rad*Math.cos(t),rad*Math.sin(t)];near(dist(X,[-1,0]),ratio*dist(X,[1,0]),"apollonius");
let h=1.2+(j%13)*.1,rr=Math.sqrt(h*h-1),Z=[h+rr*Math.cos(t),rr*Math.sin(t)];near(dist(inv(Z),[h,0]),rr,"orthinv");
let q=[.7,.15],vs=[0,1,2].map(i=>add(q,[.35*Math.cos(t+i*2*Math.PI/3),.35*Math.sin(t+i*2*Math.PI/3)])),[aa,bb,cc]=vs.map(v=>inv(v)),a=dist(bb,cc),b=dist(cc,aa),c=dist(aa,bb);near(a*Math.sqrt(sq(aa)),b*Math.sqrt(sq(bb)),"isodynamicinv");near(b*Math.sqrt(sq(bb)),c*Math.sqrt(sq(cc)),"isodynamicinv")
}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}
}
console.log(JSON.stringify(regression()));
