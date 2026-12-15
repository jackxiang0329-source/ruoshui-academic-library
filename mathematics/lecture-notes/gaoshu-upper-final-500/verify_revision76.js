"use strict";
function runTests(){
let n=0;const ok=(x,label)=>{if(!x)throw Error(label);n++};
const near=(x,y,e,label)=>ok(Math.abs(x-y)<=e*Math.max(1,Math.abs(y)),label);
const H=h=>h-2*Math.abs(Math.sin(h/2));
for(let j=1;j<=200;j++){let h=j*.07;let a=Math.sin(h/2)>=0?-h/2:Math.PI-h/2;
let f=x=>x-Math.sin(x);near(f(a+h)-f(a),H(h),1e-12,"attainment");
for(let k=0;k<20;k++){let x=k*.4;ok(f(x+h)-f(x)>=H(h)-1e-12,"lower increment")}
ok(H(h+.01)>H(h),"strict increasing");}
for(const h of [.2,.1,.05,.02]){let d=H(h),s=Math.cbrt(24*d);near((h-s)/d,.1,.001,"inverse second term")}
for(const a of [-1.4,-.6,0,.6,1.4]){
const q=x=>x**4-2*x*x+a*x,der=x=>4*x**3-4*x+a;
function bis(f,l,r){let fl=f(l);for(let i=0;i<70;i++){let m=(l+r)/2;if(f(m)*fl>0)l=m;else r=m;}return(l+r)/2;}
let t=1/Math.sqrt(3),r=[bis(der,-2,-t),bis(der,-t,t),bis(der,t,2)];
let b0=-q(r[1]),b1=Math.min(-q(r[0]),-q(r[2]));
ok(b0<b1,"nonempty b interval");
for(const frac of [.01,.1,.5,.9,.99]){let b=b0+(b1-b0)*frac;let z=x=>q(x)+b;
let roots=[bis(z,-4,r[0]),bis(z,r[0],r[1]),bis(z,r[1],r[2]),bis(z,r[2],4)];
for(let i=0;i<4;i++){near(z(roots[i]),0,1e-12,"quartic root");if(i)ok(roots[i]>roots[i-1],"ordered roots");}}
let eps=(b1-b0)*1e-7,z=x=>q(x)+b0+eps;
let x2=bis(z,r[0],r[1]),x3=bis(z,r[1],r[2]);
near((x3-x2)/Math.sqrt(eps),2/Math.sqrt(2-6*r[1]**2),.001,"splitting coefficient");
}
return n;}
console.log(runTests()+" finite checks passed; not a formal proof.");
