// 第十五轮有限数值回归；Node.js，无依赖。
function regression(){
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,k)=>[a[0]*k,a[1]*k],dot=(a,b)=>a[0]*b[0]+a[1]*b[1],cross=(a,b)=>a[0]*b[1]-a[1]*b[0],dist=(a,b)=>Math.hypot(...sub(a,b)),area=(a,b,c)=>Math.abs(cross(sub(b,a),sub(c,a)))/2,proj=(p,a,b)=>add(a,mul(sub(b,a),dot(sub(p,a),sub(b,a))/dot(sub(b,a),sub(b,a))));
let counts={contact:0,exradii:0,steiner:0,fuss:0},maxerr=0;
function near(a,b,k){const err=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));if(!(err<1e-8))throw Error(k+" "+err);maxerr=Math.max(maxerr,err);counts[k]++}
for(let j=1;j<=700;j++){
let A=[.8*Math.sin(j),.55+(j%31)*.11],B=[-2,0],C=[1.6+.2*Math.cos(j),0],a=dist(B,C),b=dist(C,A),c=dist(A,B),s=(a+b+c)/2,delta=area(A,B,C),r=delta/s,R=a*b*c/(4*delta),I=mul(add(add(mul(A,a),mul(B,b)),mul(C,c)),1/(2*s)),D=proj(I,B,C),E=proj(I,C,A),F=proj(I,A,B);
let Dp=sub(add(B,C),D),Ep=sub(add(C,A),E),Fp=sub(add(A,B),F);
near(area(D,E,F),r*delta/(2*R),"contact");near(area(Dp,Ep,Fp),area(D,E,F),"contact");
let ra=delta/(s-a),rb=delta/(s-b),rc=delta/(s-c);near(ra+rb+rc,4*R+r,"exradii");near(1/ra+1/rb+1/rc,1/r,"exradii");if(ra+rb+rc+1e-8<9*r)throw Error("harmonic");
let outer=3.1+(j%17)*.13,inner=.6+(j%11)*.09,dd=(outer-inner)*(.05+(j%81)*.01),L=dd*dd+outer*outer-inner*inner,t=2*dd*outer*outer/(L+Math.sqrt(L*L-4*dd*dd*outer*outer));if(!(dd<t&&t<dd+inner))throw Error("inversion center outside");
let c1=-t/(t*t-outer*outer),c2=(dd-t)/((dd-t)**2-inner*inner),U=Math.abs(outer/(t*t-outer*outer)),V=Math.abs(inner/((dd-t)**2-inner*inner));
near(c1,c2,"steiner");near(((U-V)/(U+V))**2,((outer-inner)**2-dd*dd)/((outer+inner)**2-dd*dd),"steiner");
let h=1.1+(j%30)*.08,low=1/h,rr=(h+low)/(Math.hypot(1,h)+Math.hypot(1,low)),ro=(h+low)/2,oy=(h-low)/2,iy=h-rr*Math.hypot(1,h),gap=Math.abs(oy-iy);
near(rr,(ro*ro-gap*gap)/Math.sqrt(2*(ro*ro+gap*gap)),"fuss");
}
return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),maxerr}
}
console.log(JSON.stringify(regression()));
