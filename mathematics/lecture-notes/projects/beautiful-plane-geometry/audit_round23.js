// 第二十三轮有限数值回归。
function regression(){let count={classification:0,polar:0,selfpolar:0,fivepoints:0,involution:0,crossratio:0,pascal:0},max=0;function near(a,b,k){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(e<1e-8))throw Error(k+" "+e);max=Math.max(max,e);count[k]++}const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],hit=(a,b,c,d)=>{let u=sub(b,a),v=sub(d,c),t=cross(sub(c,a),v)/cross(u,v);return [a[0]+t*u[0],a[1]+t*u[1]]},pt=t=>[Math.cos(t),Math.sin(t)],cr=(a,b,c,d)=>(c-a)*(d-b)/((c-b)*(d-a));
for(let j=1;j<=500;j++){let L=1+j%7,M=2+j%11,N=3+j%13,x=Math.sin(j),y=Math.cos(j),z=-x-y;near(L*y*z+M*z*x+N*x*y,-M*x*x+(N-L-M)*x*y-L*y*y,"classification");
let P=[2,.3],Q=[(1-.3*Math.sin(j))/2,Math.sin(j)];near(dot(P,Q),1,"polar");
let ar=[.1,1.1+.08*Math.sin(j),2.7+.1*Math.cos(j),4.9+.14*Math.sin(2*j)].map(pt),[A,B,C,D]=ar,p=hit(A,B,C,D),q=hit(A,C,B,D),t=hit(A,D,B,C);if([p,q,t].every(v=>Math.hypot(...v)<30)){near(dot(p,q),1,"selfpolar");near(dot(p,t),1,"selfpolar");near(dot(q,t),1,"selfpolar")}
let u=1.1+j%13*.1,v=2.6+j%11*.1,w=-.7-j%7*.2,a=v*w-u*w,b=u*v-v*w,c=u*w-u*v;near(a+b+c,0,"fivepoints");near(a*u*v+b*u*w+c*v*w,0,"fivepoints");
let aa=1+j%4,bb=.1*Math.sin(j),cc=-1-j%5,s=.3*Math.cos(j),t0=-(bb*s+cc)/(aa*s+bb);if(Number.isFinite(t0)&&Math.abs(t0)<1e5){near(aa*s*t0+bb*(s+t0)+cc,0,"involution");near(-(bb*t0+cc)/(aa*t0+bb),s,"involution")}
let ts=[-.9,-.1,.7,1.8],p0=3+j*.001;near(cr(...ts.map(t=>p0+t)),cr(...ts),"crossratio");
let six=[.1,2.2+.04*Math.sin(j),4.1,.95,3.1,5.2+.05*Math.cos(j)].map(pt),[a0,b0,c0,d0,e0,f0]=six,X=hit(a0,b0,d0,e0),Y=hit(b0,c0,e0,f0),Z=hit(c0,d0,f0,a0);if([X,Y,Z].every(v=>Math.hypot(...v)<30))near(cross(sub(Y,X),sub(Z,X)),0,"pascal");
}return {count,total:Object.values(count).reduce((a,b)=>a+b,0),max}}
console.log(JSON.stringify(regression()));
