// 第十四轮有限数值回归；Node.js，无依赖。
function regression(){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],sq=a=>dot(a,a),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),sum=a=>a.reduce(add,[0,0]),pt=t=>[Math.cos(t),Math.sin(t)];
 let counts={feuerbach:0,marden:0,hyperbola:0,lester:0,kirszbraun:0},maxerr=0;
 function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+": "+e);maxerr=Math.max(maxerr,e);counts[k]++}
 function cm(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]]}
 function conj(a){return [a[0],-a[1]]}
 function div(a,b){return mul(cm(a,conj(b)),1/sq(b))}
 function circum(A,B,C){let b=sub(B,A),c=sub(C,A),den=2*cross(b,c);return add(A,[(sq(b)*c[1]-sq(c)*b[1])/den,(b[0]*sq(c)-c[0]*sq(b))/den])}
 for(let j=1;j<=600;j++){
 let A=pt(.2+j*.009),B=pt(2.1+j*.009+.25*Math.sin(j)),C=pt(4.7+j*.009+.2*Math.cos(j)),a=dist(B,C),b=dist(C,A),c=dist(A,B),area=Math.abs(cross(sub(B,A),sub(C,A)))/2,s=(a+b+c)/2,r=area/s,N=mul(sum([A,B,C]),.5),I=mul(sum([mul(A,a),mul(B,b),mul(C,c)]),1/(2*s));
 let T=add(N,mul(sub(I,N),.5/(.5-r)));near(dist(T,N),.5,"feuerbach");near(dist(T,I),r,"feuerbach");
 for(let k=0;k<3;k++){let vs=[A,B,C],ls=[a,b,c],ra=area/(s-ls[k]),Ia=mul(sum(vs.map((v,i)=>mul(v,i===k?-ls[i]:ls[i]))),1/(2*(s-ls[k]))),Ta=add(N,mul(sub(Ia,N),.5/(.5+ra)));near(dist(Ta,N),.5,"feuerbach");near(dist(Ta,Ia),ra,"feuerbach")}
 let aa=1.1+(j%29)*.07,bb=.4+(j%11)*.04,phi=j*.041,z=[0,1,2].map(k=>cm([2*aa*Math.cos(phi+k*2*Math.PI/3),2*bb*Math.sin(phi+k*2*Math.PI/3)],pt(j*.013))),S=z.reduce((n,v)=>n+sq(v),0),Q=sum(z.map(v=>cm(v,v)));near((S+Math.hypot(...Q))/12,aa*aa,"marden");near((S-Math.hypot(...Q))/12,bb*bb,"marden");
 let u=.35+(j%13)*.07,v=1.6+(j%17)*.04,w=-2.6-(j%9)*.12,pts=[u,v,w].map(t=>[t,1/t]),O=circum(...pts),H=sub(sum(pts),mul(O,2)),Nh=mul(add(O,H),.5);near(dist(Nh,[0,0]),dist(O,pts[0])/2,"hyperbola");
 let cen=mul(sum([A,B,C]),1/3),zz=[A,B,C].map(z=>sub(z,cen)),om=pt(2*Math.PI/3),u1=mul(sum(zz.map((z,k)=>cm(z,pt(-2*Math.PI*k/3)))),1/3),v1=mul(sum(zz.map((z,k)=>cm(z,pt(2*Math.PI*k/3)))),1/3),F=mul(div(cm(v1,conj(u1)),conj(v1)),-1),Fp=mul(div(cm(u1,conj(v1)),conj(u1)),-1),o=mul(cen,-1),n=mul(o,-.5),T0=mul(o,-1);near(dist(T0,F)*dist(T0,Fp),sq(o),"lester");near(cross(sub(F,T0),sub(Fp,T0)),0,"lester");
 // Maximum of equal-radius quadratic violations for two image points:
 let x=[-1,0],y=[1,0],p=[0,.2+j*.001],r0=dist(p,x),b0=[-.7,0],b1=[.7,0],q=[0,0],phi0=Math.max(sq(sub(q,b0))-r0*r0,sq(sub(q,b1))-r0*r0);near(phi0,.49-r0*r0,"kirszbraun");
 let q1=[.1,.3],q2=[-.2,-.4],mid=mul(add(q1,q2),.5),psi=z=>sq(sub(z,b0))-r0*r0;near(psi(mid),(psi(q1)+psi(q2))/2-sq(sub(q1,q2))/4,"kirszbraun");
 }
 return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr};
}
console.log(JSON.stringify(regression()));
