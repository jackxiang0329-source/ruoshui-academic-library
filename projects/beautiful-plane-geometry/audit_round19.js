// 第十九轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),J=a=>[-a[1],a[0]],sum=a=>a.reduce(add,[0,0]),pt=t=>[Math.cos(t),Math.sin(t)],cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],div=(a,b)=>mul(cm(a,[b[0],-b[1]]),1/sq(b));
let counts={napoleon:0,radical:0,ptolemy:0,newton:0,harmonic:0,spiral:0},maxerr=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);maxerr=Math.max(maxerr,e);counts[k]++}
for(let j=1;j<=500;j++){
let tri=[[-2,0],[1.5,.2],[.5*Math.sin(j),1.1+(j%17)*.11]],g=mul(sum(tri),1/3),out=tri.map((v,i)=>sub(mid(v,tri[(i+1)%3]),mul(J(sub(tri[(i+1)%3],v)),1/(2*Math.sqrt(3))))),inn=tri.map((v,i)=>add(mid(v,tri[(i+1)%3]),mul(J(sub(tri[(i+1)%3],v)),1/(2*Math.sqrt(3))))),area=Math.abs(cross(sub(tri[1],tri[0]),sub(tri[2],tri[0])))/2;
near(dist(mul(sum(out),1/3),g),0,"napoleon");near(dist(mul(sum(inn),1/3),g),0,"napoleon");near(Math.sqrt(3)/4*(sq(sub(out[0],out[1]))-sq(sub(inn[0],inn[1]))),area,"napoleon");
let U=[-1,.2],V=[2,.4],r=.6+(j%11)*.15,s=.7+(j%13)*.11,h=dist(U,V),T=add(U,mul(sub(V,U),(h*h+r*r-s*s)/(2*h*h))),Y=add(T,mul(J(sub(V,U)),Math.sin(j)));near(sq(sub(Y,U))-r*r,sq(sub(Y,V))-s*s,"radical");
let abc=[.4,1.7+.1*Math.sin(j),3.4,5.4].map(t=>pt(t+j*.003)),[A,B,C,D]=abc,inv=x=>mul(sub(x,D),1/sq(sub(x,D))),[a,b,c]=[A,B,C].map(inv);near(dist(a,c),dist(a,b)+dist(b,c),"ptolemy");
let ns=[.05,1.6+.06*Math.sin(j),3.1,4.9+.1*Math.cos(j)].map(pt),quad=ns.map((u,i)=>{let v=ns[(i+1)%4],den=cross(u,v);return [(v[1]-u[1])/den,(u[0]-v[0])/den]});near(cross(mid(quad[0],quad[2]),mid(quad[1],quad[3])),0,"newton");
let p=r/(r+s),q=r/(r-s);if(Math.abs(r-s)>1e-9)near((p/(p-1))/(q/(q-1)),-1,"harmonic");
let angle=.55+(j%27)*.055,a0=[.8,0],b0=[2.6,0],c0=mul(pt(angle),1.3),d0=mul(pt(angle),2.2+.11*Math.sin(j)),z=div(sub(d0,c0),sub(b0,a0)),m=div(sub(c0,cm(z,a0)),sub([1,0],z));near(cross(sub(c0,m),cm(z,sub(a0,m))),0,"spiral");near(dist(cm(z,sub(a0,m)),sub(c0,m)),0,"spiral");near(dist(cm(z,sub(b0,m)),sub(d0,m)),0,"spiral");
}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}
}
console.log(JSON.stringify(regression()));
