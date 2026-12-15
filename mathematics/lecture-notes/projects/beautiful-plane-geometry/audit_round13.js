// 第十三轮数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),mid=(a,b)=>mul(add(a,b),.5),sum=a=>a.reduce(add,[0,0]),pt=t=>[Math.cos(t),Math.sin(t)];
let counts={euler:0,excenter:0,orthocenters:0,centroids:0,ptolemysecond:0},maxerr=0,skipped=0;
function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+": "+e);maxerr=Math.max(maxerr,e);counts[k]++}
function hit(a,b,c,d){let u=sub(b,a),v=sub(d,c);return add(a,mul(u,cross(sub(c,a),v)/cross(u,v)))}
for(let j=1;j<=720;j++){
let A=pt(.3+j*.004),B=pt(2.4+j*.004+.19*Math.sin(j)),C=pt(4.65+j*.004+.24*Math.cos(j)),a=dist(B,C),b=dist(C,A),c=dist(A,B),area=Math.abs(cross(sub(B,A),sub(C,A)))/2,s=(a+b+c)/2;
let I=mul(sum([mul(A,a),mul(B,b),mul(C,c)]),1/(2*s)),Ia=mul(sum([mul(A,-a),mul(B,b),mul(C,c)]),1/(2*(s-a))),M=mid(I,Ia),r=area/s,ra=area/(s-a);
near(sq(I),1-2*r,"euler");near(dist(I,M),dist(B,M),"euler");near(sq(Ia),1+2*ra,"excenter");near(sq(M),1,"excenter");near(dist(Ia,M)*dist(Ia,A),2*ra,"excenter");
let quad=[.2,.95+.13*Math.sin(j),2.7+.24*Math.cos(j),4.9+.12*Math.sin(2*j)].map(t=>pt(t+j*.009)),W=sum(quad),S=mul(W,.5),G=mul(W,.25);
for(let i=0;i<4;i++){let H=sum(quad.filter((_,k)=>k!==i)),Gi=mul(H,1/3);near(dist(mid(quad[i],H),S),0,"orthocenters");near(dist(H,W),1,"orthocenters");near(dist(Gi,add(G,mul(sub(quad[i],G),-1/3))),0,"centroids");near(dist(Gi,mul(W,1/3)),1/3,"centroids")}
let [U,V,Z,T]=quad,aa=dist(U,V),bb=dist(V,Z),cc=dist(Z,T),dd=dist(T,U),X=hit(U,Z,V,T);
near(dist(U,Z)/dist(V,T),(aa*dd+bb*cc)/(aa*bb+cc*dd),"ptolemysecond");near(dist(U,X)/dist(T,X),aa/cc,"ptolemysecond");near(dist(U,X)/dist(V,X),dd/bb,"ptolemysecond");
}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr,skipped};
}
console.log(JSON.stringify(regression()));
